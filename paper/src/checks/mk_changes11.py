#!/usr/bin/env python3
# checks/mk_changes11.py HH:MM : stage 11.  Writes changes-stage11-wording.md (old and new wording of every paragraph changed since
# stage 10, by checks/sdiff.py) and checks/changes-stage11.md (Section 14 of paper/changes.md) from checks/changes-stage11-base.md.
# The line of the final build is read from /tmp/build11.txt.
import sys, os, re, subprocess, filecmp, glob, zipfile, hashlib
UU = re.compile(r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}')
T = sys.argv[1]
import datetime; _d = datetime.datetime.now(datetime.timezone.utc); D = '%d %s %d' % (_d.day, _d.strftime('%B'), _d.year)
OLD = '../paper-stage10-base11'   # the sources of stage 10 with one phrase of Section 10 in its new wording (Section 14 of changes.md, item 6)
files = [f for f in sorted(glob.glob('*.tex')) if os.path.exists(OLD + '/' + f) and not filecmp.cmp(f, OLD + '/' + f, shallow=False)
         and not f.startswith('aJ-') and not f.startswith('standalone-')]
tpl = [f for f in sorted(glob.glob('checks/aJ-tpl-*.tex')) if not filecmp.cmp(f, OLD + '/' + f, shallow=False)]
out = ['# Stage 11: old and new wording of every paragraph changed since stage 10', '',
       'Owner: reductions agent. Generated %s UTC, %s, by `checks/mk_changes11.py` with `checks/sdiff.py`, from the sources of stage 11 against the sources of stage 10 (`paper/paper-src.zip` of stage 10, sha256 0fbcf1fa6bf716ff4ef2187bba1942026ca3800e5f6084c8fcd59c255eedc07d; in the diff base one phrase of Section 10, the reason of exception (e), stands in its new wording, by `paper/changes.md`, Section 14, item 6). `paper/changes.md`, Section 14, says why each place was changed. Appendix J is generated from the six templates `checks/aJ-tpl-0.tex` to `checks/aJ-tpl-5.tex` of the source archive, and its changes are shown in the templates; the rows of its tables of files are not sentences and are listed as changed lines. No numbered statement and no proof is among the changed paragraphs (`checks/stmt_diff.py`). Sub-agent task: none.' % (T, D), '']
rows = []
for f in files + tpl:
    r = subprocess.run([sys.executable, 'checks/sdiff.py', OLD, '.', f], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    m = re.search(r'(\d+) changed paragraphs', r.stderr); assert m, r.stderr
    rows.append((f, int(m.group(1))))
    out += ['## `%s`' % f, '', r.stdout.rstrip('\n'), '']
wtxt = '\n'.join(out) + '\n'; assert not UU.findall(wtxt)
open('changes-stage11-wording.md', 'w').write(wtxt)
unchanged = [f for f in sorted(glob.glob('*.tex')) if os.path.exists(OLD + '/' + f) and filecmp.cmp(f, OLD + '/' + f, shallow=False) and not f.startswith('aJ-') and not f.startswith('standalone-')]
tab = ['| source file | changed paragraphs |', '|---|---|'] + ['| `%s` | %d |' % x for x in rows]
tab += ['', 'Unchanged, byte for byte: ' + ', '.join('`%s`' % f for f in unchanged) + '.']
allf = [f for f in sorted(glob.glob('*.tex')) if not f.startswith('standalone-')]
st = subprocess.run([sys.executable, 'checks/stmt_diff.py', OLD, '.'] + allf, capture_output=True, text=True).stdout
envs = sum(int(x) for x in re.findall(r'environments \d+ -> (\d+);', st))
m = re.search(r'total environments with a changed text: (\d+)', st); assert m
onlyold = sum(int(x) for x in re.findall(r'only in old (\d+)', st)); onlynew = sum(int(x) for x in re.findall(r'only in new (\d+)', st))
stmt = '%d source files, %d environments (numbered statements and proofs); only in stage 10: %d; only in stage 11: %d; with a changed text: %s' % (len(allf), envs, onlyold, onlynew, m.group(1))
assert m.group(1) == '0' and onlyold == 0 and onlynew == 0, stmt
s9 = open('s9-status.tex').read()
mac = lambda n: re.search(r'\\newcommand\{\\%s\}\{(.*)\}' % n, s9).group(1)
sha = re.sub(r'\\sha\{|\}|\\allowbreak ', '', mac('STSHA'))
gl = open('/tmp/gen_aJ.out').read()
mm = re.search(r'manifest: (\d+) lines, sha256 ([0-9a-f]+)', gl); mb = re.search(r'members: (\d+) lines', gl)
docrows = sum(1 for l in open('aJ-docs.tex') if l.startswith('\\path{'))
same = open('../paper-stage10-full/artifacts.sha256').read() == open('artifacts.sha256').read() and open('../paper-stage10-full/artifacts-members.sha256').read() == open('artifacts-members.sha256').read()
mansame = ('The two manifests are, byte for byte, those of stage 10 (computed).' if same else 'The manifests differ from those of stage 10 (computed): %s lines of files now.' % mm.group(1))
base = open('checks/changes-stage11-base.md').read()
for k, v in (('{TIME}', T), ('{STMT}', stmt), ('{PARTABLE}', '\n'.join(tab)), ('{BUILD}', open('/tmp/build11.txt').read().strip()),
             ('{STV}', mac('STV')), ('{STT}', mac('STT')), ('{STD}', mac('STD')), ('{DATE}', D), ('{STSHA}', sha),
             ('{MANIFEST}', 'manifest of the files: %s lines; members of archives: %s lines' % (mm.group(1), mb.group(1))), ('{DOCROWS}', str(docrows)), ('{MANSAME}', mansame)):
    assert k in base, k
    base = base.replace(k, v)
assert '{' not in re.sub(r'\$[^$]*\$|`[^`]*`', '', base), re.findall(r'\{[A-Z]+\}', base)
open('checks/changes-stage11.md', 'w').write(base)
print('changes-stage11-wording.md', os.path.getsize('changes-stage11-wording.md'), 'bytes;', 'checks/changes-stage11.md', os.path.getsize('checks/changes-stage11.md'), 'bytes;', stmt)
for x in rows: print('  %s: %d' % x)
