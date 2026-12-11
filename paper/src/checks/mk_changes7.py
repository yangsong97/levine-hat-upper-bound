#!/usr/bin/env python3
# checks/mk_changes7.py HH:MM : stage 7.  Writes changes-stage7-wording.md (old and new wording of every paragraph changed since
# stage 6, by checks/sdiff.py) and checks/changes-stage7.md (Section 10 of paper/changes.md) from checks/changes-stage7-base.md.
# The line of the final build is read from /tmp/build7.txt.
import sys, os, re, subprocess, filecmp, glob
T = sys.argv[1]
OLD = '../paper-stage6-full'
files = [f for f in sorted(glob.glob('*.tex')) if os.path.exists(OLD + '/' + f) and not filecmp.cmp(f, OLD + '/' + f, shallow=False)
         and not f.startswith('aJ-') and not f.startswith('standalone-')]
tpl = [f for f in sorted(glob.glob('checks/aJ-tpl-*.tex')) if not filecmp.cmp(f, OLD + '/' + f, shallow=False)]
out = ['# Stage 7: old and new wording of every paragraph changed since stage 6', '',
       'Owner: reductions agent. Generated %s UTC, 19 November 2026, by `checks/mk_changes7.py` with `checks/sdiff.py`, from the sources of stage 7 against the sources of stage 6 (`paper/paper-src.zip` of stage 6, sha256 bfda3d757cfd5505acd81ee78237cd7ad0e025cc135457895d9dbce7cf863caa). `paper/changes.md`, Section 10, says why each place was changed. Appendix J is generated from the six templates `checks/aJ-tpl-0.tex` to `checks/aJ-tpl-5.tex` of the source archive, and its changes are shown in the templates; the rows of its tables of files are not sentences and are listed as changed lines. No numbered statement and no proof is among the changed paragraphs (`checks/stmt_diff.py`).' % T, '']
rows = []
for f in files + tpl:
    r = subprocess.run([sys.executable, 'checks/sdiff.py', OLD, '.', f], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    m = re.search(r'(\d+) changed paragraphs', r.stderr); assert m, r.stderr
    rows.append((f, int(m.group(1))))
    out += ['## `%s`' % f, '', r.stdout.rstrip('\n'), '']
open('changes-stage7-wording.md', 'w').write('\n'.join(out) + '\n')
unchanged = [f for f in sorted(glob.glob('*.tex')) if os.path.exists(OLD + '/' + f) and filecmp.cmp(f, OLD + '/' + f, shallow=False) and not f.startswith('aJ-') and not f.startswith('standalone-')]
tab = ['| source file | changed paragraphs |', '|---|---|'] + ['| `%s` | %d |' % x for x in rows]
tab += ['', 'Unchanged, byte for byte: ' + ', '.join('`%s`' % f for f in unchanged) + '.']
allf = [f for f in sorted(glob.glob('*.tex')) if not f.startswith('standalone-')]
st = subprocess.run([sys.executable, 'checks/stmt_diff.py', OLD, '.'] + allf, capture_output=True, text=True).stdout
envs = sum(int(x) for x in re.findall(r'environments \d+ -> (\d+);', st))
m = re.search(r'total environments with a changed text: (\d+)', st); assert m
onlyold = sum(int(x) for x in re.findall(r'only in old (\d+)', st)); onlynew = sum(int(x) for x in re.findall(r'only in new (\d+)', st))
stmt = '%d source files, %d environments (numbered statements and proofs); only in stage 6: %d; only in stage 7: %d; with a changed text: %s' % (len(allf), envs, onlyold, onlynew, m.group(1))
assert m.group(1) == '0' and onlyold == 0 and onlynew == 0, stmt
s9 = open('s9-status.tex').read()
mac = lambda n: re.search(r'\\newcommand\{\\%s\}\{(.*)\}' % n, s9).group(1)
sha = re.sub(r'\\sha\{|\}|\\allowbreak ', '', mac('STSHA'))
gl = open('/tmp/gen_aJ.out').read()
mm = re.search(r'manifest: (\d+) lines, sha256 ([0-9a-f]+)', gl); mb = re.search(r'members: (\d+) lines', gl)
docrows = sum(1 for l in open('aJ-docs.tex') if l.startswith('\\path{'))
base = open('checks/changes-stage7-base.md').read()
for k, v in (('{TIME}', T), ('{STMT}', stmt), ('{PARTABLE}', '\n'.join(tab)), ('{BUILD}', open('/tmp/build7.txt').read().strip()),
             ('{STV}', mac('STV')), ('{STT}', mac('STT')), ('{STSHA}', sha),
             ('{MANIFEST}', 'manifest of the files: %s lines; members of archives: %s lines' % (mm.group(1), mb.group(1))), ('{DOCROWS}', str(docrows))):
    assert k in base, k
    base = base.replace(k, v)
assert '{' not in re.sub(r'\$[^$]*\$|`[^`]*`', '', base), re.findall(r'\{[A-Z]+\}', base)
open('checks/changes-stage7.md', 'w').write(base)
print('changes-stage7-wording.md', os.path.getsize('changes-stage7-wording.md'), 'bytes;', 'checks/changes-stage7.md', os.path.getsize('checks/changes-stage7.md'), 'bytes;', stmt)
for x in rows: print('  %s: %d' % x)
