#!/usr/bin/env python3
# mk_changes4.py HH:MM : writes checks/changes-stage4.md (Section 7 of paper/changes.md) and changes-stage4-wording.md
import sys, re, os, hashlib, subprocess, difflib
sys.path.insert(0, 'checks')
import sdiff
P = '/home/factory-user/work/hats/paper/'
OLD = '/home/factory-user/work/hats/paper-stage3'
T = sys.argv[1]
base = open(P + 'checks/changes-stage4-base.md').read()
sha = lambda f: hashlib.sha256(open(f, 'rb').read()).hexdigest()
released = [('s1-intro.tex', 1), ('s2-definitions.tex', 1), ('s3-descent.tex', 1), ('aA-descent.tex', 1), ('s4-level5.tex', 2), ('s5-level6.tex', 2), ('s6-level7.tex', 2),
            ('aD-topblind.tex', 2), ('aE-twotop.tex', 2), ('aH-level6.tex', 2), ('aI-level7.tex', 2), ('aF1-pairs-QD.tex', 3), ('aF2-pairs-EF.tex', 3), ('aG-trees.tex', 3), ('preamble.tex', 1), ('main.tex', 1)]
sd = {}
for f, st in released:
    out = []; n = sdiff.run(OLD, P.rstrip('/'), f, out); sd[f] = (n, out)
def kinds(out):
    c = {}
    for x in out:
        m = re.match(r'- \*\*[^*]+\*\* \(([^;,)]+)', x)
        if m: c[m.group(1)] = c.get(m.group(1), 0) + 1
    return ', '.join('%d %s%s' % (v, k, '' if v == 1 else 's') for k, v in sorted(c.items(), key=lambda kv: -kv[1]))
rows = []; unchanged = []
for f, st in released:
    n, out = sd[f]
    if n == 0: unchanged.append('`%s`' % f)
    else: rows.append('| `%s` | stage %d | %d | %s |' % (f, st, n, kinds(out)))
def para_table(f):
    n, out = sd[f]
    r = ['| line (old / new) | kind | begins | places |', '|---|---|---|---|']
    for x in out:
        if not x.startswith('- **'): continue
        x = x.split('\n')[0]
        m = re.match(r'- \*\*[^,]+, ([^*]+)\*\* \((.*?)\)?: ?`(.*?)\.\.\.`', x) or re.match(r'- \*\*[^,]+, ([^*]+)\*\* \((.*?), begins `(.*?)\.\.\.`', x)
        assert m, x[:200]
        nums = re.findall(r'\d+', m.group(1))
        where = ' / '.join(nums) if len(nums) == 2 else (('- / ' + nums[0]) if m.group(1).startswith('new') else (nums[0] + ' / -'))
        pl = re.search(r'\): (\d+) place', x)
        r.append('| %s | %s | `%s` | %s |' % (where, m.group(2).replace('; ', ', '), m.group(3)[:60].replace('|', '/'), pl.group(1) if pl else ''))
    return '\n'.join(r)
st = subprocess.run(['python3', 'checks/stmt_diff.py', OLD, '.'] + [f for f, s in released if f not in ('preamble.tex', 'main.tex')], capture_output=True, text=True, cwd=P).stdout.strip()
# stage 4a against now
a = open('/tmp/stage4a/aB-inputs.tex').read().split('\n'); b = open(P + 'aB-inputs.tex').read().split('\n')
d = [l for l in difflib.unified_diff(a, b, 'stage4a', 'stage4', n=0, lineterm='') if not l.startswith('@@')]
diff4a = ('```\n' + '\n'.join(x[:700] for x in d) + '\n```') if d else 'none; the two files are identical.'
q = open('/home/factory-user/work/hats/audit/patch-Q1-changes.md').read()
i = q.index('| no. | state in BASE before the patch'); j = q.index('\n\n', i)
q1 = q[i:j].replace('BASE', 'the working copy')
man = [l for l in open(P + 'artifacts.sha256').read().split('\n') if l]
stv = re.search(r'\\newcommand\{\\STV\}\{(\d+)\}', open(P + 's9-status.tex').read()).group(1)
word = ['# Old and new wording of every paragraph of a released file that changed between stage 3 and stage 4', '',
        'Owner: reductions agent. Generated %s UTC, 19 November 2026, by `checks/sdiff.py` from the source files of stage 3 (`paper/paper-src.zip`, sha256 4e91917b6d8fe489b200e4ee1300e377d25d4c94f05add88200b1b01bfc50def) and of stage 4. A paragraph is a line of the source. For a changed paragraph the entry gives the sentences that were replaced (OLD) and the sentences that stand in their place (NEW), in full, in the notation of the source. `paper/changes.md`, Section 7, says why.' % T, '']
for f, s_ in released:
    n, out = sd[f]
    if n: word += ['## `%s` (%d changed paragraphs)' % (f, n), ''] + out + ['']
wtxt = '\n'.join(word) + '\n'
open(P + 'changes-stage4-wording.md', 'w').write(wtxt)
rep = {'{T}': T, '{WORDING_BYTES}': f"{len(wtxt.encode()):,}", '{SHA_AB}': sha(P + 'aB-inputs.tex'), '{DIFF_4A}': diff4a, '{STMT_DIFF}': st,
       '{FILE_TABLE}': '\n'.join(rows), '{UNCHANGED}': ', '.join(unchanged), '{Q1_TABLE}': q1, '{MAN_FILES}': f"{len(man):,}", '{MAN_BYTES}': f"{sum(int(l.split('  ')[1]) for l in man):,}", '{STV}': stv}
for f in ['s4-level5.tex', 's6-level7.tex', 'aA-descent.tex', 'aD-topblind.tex', 'aE-twotop.tex', 'aH-level6.tex', 'aI-level7.tex']:
    rep['{SDIFF:%s}' % f] = '\n'.join(sd[f][1])
for f in ['aF1-pairs-QD.tex', 'aF2-pairs-EF.tex', 'aG-trees.tex']:
    rep['{PARA_TABLE:%s}' % f] = para_table(f)
for k, v in rep.items():
    assert k in base, k
    base = base.replace(k, v)
open(P + 'checks/changes-stage4.md', 'w').write(base)
print('changes-stage4.md', len(base.encode()), 'bytes; wording', len(wtxt.encode()), 'bytes; files changed', len(rows), 'unchanged', len(unchanged))
