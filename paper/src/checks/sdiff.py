#!/usr/bin/env python3
# sdiff.py OLDDIR NEWDIR FILE... : for every paragraph (line) of FILE that differs between the two directories,
# the sentences that were removed and the sentences that stand in their place (old and new wording, in full).
import sys, re, difflib
def sents(s):
    return [x for x in re.split(r'(?<=[.!?;:])\s+(?=[A-Z\\(`\[$])', s) if x]
def para_kind(line, before):
    if line.startswith('\\path{') or re.match(r'^\\def\\UrlBreaks', line) or (' & ' in line and line.rstrip().endswith('\\\\')) or line.rstrip().endswith('\\\\'): return 'table row'
    return None
def run(old, new, f, out):
    a = open(old + '/' + f).read().split('\n'); b = open(new + '/' + f).read().split('\n')
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    n = 0; prov = False
    # which new lines are inside a provenance environment
    inprov = []; flag = False
    for l in b:
        if '\\begin{provenance}' in l: flag = True
        inprov.append(flag)
        if '\\end{provenance}' in l: flag = False
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal': continue
        pairs = []
        if tag == 'replace' and i2 - i1 == j2 - j1:
            pairs = [(a[i1 + k], b[j1 + k], i1 + k + 1, j1 + k + 1) for k in range(i2 - i1)]
        else:
            # pair the lines that begin alike, list the others as removed or added
            used = set()
            for k in range(i1, i2):
                m = [j for j in range(j1, j2) if j not in used and a[k][:40] == b[j][:40]]
                if m: used.add(m[0]); pairs.append((a[k], b[m[0]], k + 1, m[0] + 1))
                else: pairs.append((a[k], None, k + 1, None))
            for j in range(j1, j2):
                if j not in used: pairs.append((None, b[j], None, j + 1))
        for o, nw, lo, ln in pairs:
            if not (o or '').strip() and not (nw or '').strip(): continue   # empty lines only
            n += 1
            ref = nw if nw else o
            kind = 'provenance paragraph' if (ln and inprov[ln - 1]) else (para_kind(ref, None) or 'paragraph')
            head = ref[:70].replace('|', '/')
            if o is None:
                out.append(f"- **{f}, new line {ln}** ({kind}; new line): `{head}...`\n  - NEW: {nw}")
                continue
            if nw is None:
                out.append(f"- **{f}, old line {lo}** ({kind}; line removed): `{head}...`\n  - OLD: {o}")
                continue
            A = sents(o); B = sents(nw)
            s2 = difflib.SequenceMatcher(None, A, B, autojunk=False)
            items = []
            for t, x1, x2, y1, y2 in s2.get_opcodes():
                if t == 'equal': continue
                items.append((' '.join(A[x1:x2]), ' '.join(B[y1:y2])))
            out.append(f"- **{f}, old line {lo}, new line {ln}** ({kind}, begins `{head}...`): {len(items)} place(s).")
            for oo, nn in items:
                out.append(f"  - OLD: {oo if oo else '(nothing)'}\n  - NEW: {nn if nn else '(removed)'}")
    return n
if __name__ == '__main__':
    out = []
    for f in sys.argv[3:]:
        k = len(out); n = run(sys.argv[1], sys.argv[2], f, out)
        print(f"## {f}: {n} changed paragraphs, {sum(len(x.encode()) for x in out[k:])} bytes", file=sys.stderr)
    print('\n'.join(out))
