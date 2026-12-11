#!/usr/bin/env python3
# checks/mk_changes8.py HH:MM : stage 8.  Writes changes-stage8-wording.md (old and new wording of every paragraph changed since
# stage 7, by checks/sdiff.py) and checks/changes-stage8.md (Section 11 of paper/changes.md) from checks/changes-stage8-base.md.
# The line of the final build is read from /tmp/build8.txt.
import sys, os, re, subprocess, filecmp, glob, zipfile, hashlib
UU = re.compile(r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}')
T = sys.argv[1]
import datetime; _d = datetime.datetime.now(datetime.timezone.utc); D = '%d %s %d' % (_d.day, _d.strftime('%B'), _d.year)
OLD = '../paper-stage7-full'
files = [f for f in sorted(glob.glob('*.tex')) if os.path.exists(OLD + '/' + f) and not filecmp.cmp(f, OLD + '/' + f, shallow=False)
         and not f.startswith('aJ-') and not f.startswith('standalone-')]
tpl = [f for f in sorted(glob.glob('checks/aJ-tpl-*.tex')) if not filecmp.cmp(f, OLD + '/' + f, shallow=False)]
out = ['# Stage 8: old and new wording of every paragraph changed since stage 7', '',
       'Owner: reductions agent. Generated %s UTC, %s, by `checks/mk_changes8.py` with `checks/sdiff.py`, from the sources of stage 8 against the sources of stage 7 (`paper/paper-src.zip` of stage 7, sha256 572e6f68c2c851fc402b615f4fdec803a2fe7567aec3bcc9155ce88ce116ea68). `paper/changes.md`, Section 11, says why each place was changed. Appendix J is generated from the six templates `checks/aJ-tpl-0.tex` to `checks/aJ-tpl-5.tex` of the source archive, and its changes are shown in the templates; the rows of its tables of files are not sentences and are listed as changed lines. No numbered statement and no proof is among the changed paragraphs (`checks/stmt_diff.py`). In the old wording of one paragraph of Appendix J (`checks/aJ-tpl-1.tex`) the name of a file contained the identifier of a session; it is shown here as `[identifier of the session]`. Sub-agent task: none.' % (T, D), '']
rows = []
for f in files + tpl:
    r = subprocess.run([sys.executable, 'checks/sdiff.py', OLD, '.', f], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    m = re.search(r'(\d+) changed paragraphs', r.stderr); assert m, r.stderr
    rows.append((f, int(m.group(1))))
    out += ['## `%s`' % f, '', r.stdout.rstrip('\n'), '']
wtxt = '\n'.join(out) + '\n'; nmask = len(UU.findall(wtxt)); assert nmask == 1, nmask
open('changes-stage8-wording.md', 'w').write(UU.sub('[identifier of the session]', wtxt))
unchanged = [f for f in sorted(glob.glob('*.tex')) if os.path.exists(OLD + '/' + f) and filecmp.cmp(f, OLD + '/' + f, shallow=False) and not f.startswith('aJ-') and not f.startswith('standalone-')]
tab = ['| source file | changed paragraphs |', '|---|---|'] + ['| `%s` | %d |' % x for x in rows]
tab += ['', 'Unchanged, byte for byte: ' + ', '.join('`%s`' % f for f in unchanged) + '.']
allf = [f for f in sorted(glob.glob('*.tex')) if not f.startswith('standalone-')]
st = subprocess.run([sys.executable, 'checks/stmt_diff.py', OLD, '.'] + allf, capture_output=True, text=True).stdout
envs = sum(int(x) for x in re.findall(r'environments \d+ -> (\d+);', st))
m = re.search(r'total environments with a changed text: (\d+)', st); assert m
onlyold = sum(int(x) for x in re.findall(r'only in old (\d+)', st)); onlynew = sum(int(x) for x in re.findall(r'only in new (\d+)', st))
stmt = '%d source files, %d environments (numbered statements and proofs); only in stage 7: %d; only in stage 8: %d; with a changed text: %s' % (len(allf), envs, onlyold, onlynew, m.group(1))
assert m.group(1) == '0' and onlyold == 0 and onlynew == 0, stmt
s9 = open('s9-status.tex').read()
mac = lambda n: re.search(r'\\newcommand\{\\%s\}\{(.*)\}' % n, s9).group(1)
sha = re.sub(r'\\sha\{|\}|\\allowbreak ', '', mac('STSHA'))
gl = open('/tmp/gen_aJ.out').read()
mm = re.search(r'manifest: (\d+) lines, sha256 ([0-9a-f]+)', gl); mb = re.search(r'members: (\d+) lines', gl)
docrows = sum(1 for l in open('aJ-docs.tex') if l.startswith('\\path{'))
# identifiers in the diffs and patches that the archive takes over from the archive of stage 7 (replaced when the archive is packed)
S = os.environ['HATS_FOLDER']
zb = open(S + 'paper/paper-src.zip', 'rb').read(); assert hashlib.sha256(zb).hexdigest().startswith('572e6f68')
Z = zipfile.ZipFile(S + 'paper/paper-src.zip'); nid = {'diffs': [0, 0], 'patches': [0, 0]}; nhost = 0
for n in Z.namelist():
    for d in nid:
        if n.startswith('paper-src/%s/' % d) and not n.endswith('/'):
            t = Z.read(n).decode('utf8', 'replace'); k = len(UU.findall(t)); nhost += len(re.findall(r'mission-[0-9a-f]{8}-\.\.\.', t))
            if k: nid[d][0] += k; nid[d][1] += 1
assert nhost == 1, nhost
idrec = '%d occurrences in %d diffs and %d occurrences in %d patch files of the archive of stage 7, and one host name of a machine, cut short, in one further patch file' % (nid['diffs'][0], nid['diffs'][1], nid['patches'][0], nid['patches'][1])
held = '../paper-stage8-held/artifacts.sha256'
same = open(held).read() == open('artifacts.sha256').read() and open('../paper-stage8-held/artifacts-members.sha256').read() == open('artifacts-members.sha256').read()
mansame = ('The two manifests are, byte for byte, those of the build of 20 November 2026 (computed).' if same else 'The manifests differ from those of the build of 20 November 2026 (computed).')
assert same
base = open('checks/changes-stage8-base.md').read()
for k, v in (('{TIME}', T), ('{STMT}', stmt), ('{PARTABLE}', '\n'.join(tab)), ('{BUILD}', open('/tmp/build8.txt').read().strip()),
             ('{STV}', mac('STV')), ('{STT}', mac('STT')), ('{STD}', mac('STD')), ('{DATE}', D), ('{STSHA}', sha),
             ('{MANIFEST}', 'manifest of the files: %s lines; members of archives: %s lines' % (mm.group(1), mb.group(1))), ('{DOCROWS}', str(docrows)), ('{IDREC}', idrec), ('{MANSAME}', mansame)):
    assert k in base, k
    base = base.replace(k, v)
assert '{' not in re.sub(r'\$[^$]*\$|`[^`]*`', '', base), re.findall(r'\{[A-Z]+\}', base)
open('checks/changes-stage8.md', 'w').write(base)
print('changes-stage8-wording.md', os.path.getsize('changes-stage8-wording.md'), 'bytes;', 'checks/changes-stage8.md', os.path.getsize('checks/changes-stage8.md'), 'bytes;', stmt)
for x in rows: print('  %s: %d' % x)
