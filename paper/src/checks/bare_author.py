#!/usr/bin/env python3
# bare_author.py [DIR] : lists every place of the sources of the paper where the words "the author", "the author's" or "the authors"
# stand without "of" after them (a "bare" use), with the line, whether the place lies inside a numbered statement or a proof,
# the words around it, and its meaning from the table checks/bare-author-meanings.tsv.  Written for finding S10-1 of Verifier 2's
# check of stage 10.  Output: checks/bare-author-list.txt (with the option --write).  Appendix J is read in its templates.
import re, sys, os, glob, hashlib
args = [a for a in sys.argv[1:] if not a.startswith('--')]
P = (args[0].rstrip('/') + '/') if args else os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
ENVS = ['theorem', 'lemma', 'proposition', 'corollary', 'definition', 'remark', 'example', 'computation', 'assumption', 'claim', 'proof', 'conjecture', 'fact', 'convention', 'notation']
def env_spans(t):
    out = []; pos = 0
    for m in re.finditer(r'\\begin\{(%s)\*?\}' % '|'.join(ENVS), t):
        if m.start() < pos: continue
        e = re.search(r'\\end\{%s\*?\}' % m.group(1), t[m.end():])
        if not e: continue
        out.append((m.start(), m.end() + e.end(), m.group(1))); pos = m.end() + e.end()
    return out
def files():
    fs = [f for f in sorted(glob.glob(P + '*.tex')) if not os.path.basename(f).startswith(('standalone-', 'aJ-computations'))]
    return [f[len(P):] for f in fs] + ['checks/aJ-tpl-%d.tex' % k for k in range(6)]
# "of" followed by a number is a date ("the author of 19 November"), so that such a place counts as bare
WORD = re.compile(r"\b([Tt]he)\s+(authors?)(['\u2019]s)?\b(?!\s+of\s+(?!\d))")
ANY = re.compile(r"\b[Aa]uthors?\b")
def norm(s): return ' '.join(s.split())
def occurrences():
    occ = []
    for f in files():
        t = open(P + f).read(); spans = env_spans(t)
        for m in WORD.finditer(t):
            line = t.count('\n', 0, m.start()) + 1
            env = next((n for a, b, n in spans if a <= m.start() < b), '')
            before = norm(t[max(0, m.start() - 700):m.start()]); after = norm(t[m.end():m.end() + 400])
            key = hashlib.sha1((f + '|' + before[-60:] + '|' + m.group(0) + '|' + after[:60]).encode()).hexdigest()[:10]
            occ.append(dict(file=f, line=line, env=env, before=before, word=norm(m.group(0)), after=after, key=key, start=m.start(), end=m.end()))
    return occ
def main():
    occ = occurrences()
    mean = {}
    mf = P + 'checks/bare-author-meanings.tsv'
    if os.path.exists(mf):
        for l in open(mf).read().split('\n'):
            if l.strip() and not l.startswith('#'):
                k, v = l.split('\t', 1); mean[k] = v
    if '--raw' in sys.argv:
        sel = [a[len('--only='):] for a in sys.argv if a.startswith('--only=')]
        for o in occ:
            if sel and not any(o['file'].startswith(s) for s in sel): continue
            CB = int(([a[5:] for a in sys.argv if a.startswith('--cb=')] or ['150'])[0]); CA = int(([a[5:] for a in sys.argv if a.startswith('--ca=')] or ['120'])[0])
            print('%s %s:%d%s | ...%s [[%s]] %s...' % (o['key'], o['file'], o['line'], (' {' + o['env'] + '}') if o['env'] else '', o['before'][-CB:], o['word'], o['after'][:CA]))
    by = {}
    for o in occ: by[o['file']] = by.get(o['file'], 0) + 1
    total_any = 0
    for f in files(): total_any += len(ANY.findall(open(P + f).read()))
    out = ['# checks/bare-author-list.txt : every place of the sources of the paper where "the author", "the author\'s" or "the authors"',
           '# stands without "of" after it, with its meaning.  Made by checks/bare_author.py from the table checks/bare-author-meanings.tsv.',
           '# Places: %d in %d files (the word "author" or "authors" in any form: %d).  Inside a numbered statement or a proof: %d.' % (len(occ), len(by), total_any, sum(1 for o in occ if o['env'])),
           '# Columns: file:line; {environment} if the place lies inside a numbered statement or a proof; the words around the place; after =>, the meaning.']
    miss = 0
    for o in occ:
        m = mean.get(o['key'])
        if m is None: miss += 1; m = 'NOT CLASSIFIED'
        out.append('%s:%d%s | ...%s [[%s]] %s... => %s' % (o['file'], o['line'], (' {' + o['env'] + '}') if o['env'] else '', o['before'][-90:], o['word'], o['after'][:70], m))
    unused = [k for k in mean if k not in {o['key'] for o in occ}]
    print('bare places: %d in %d files; inside an environment: %d; not classified: %d; rows of the table without a place: %d' % (len(occ), len(by), sum(1 for o in occ if o['env']), miss, len(unused)))
    for f in sorted(by): print('  %-28s %d' % (f, by[f]))
    if '--write' in sys.argv:
        assert miss == 0 and not unused, (miss, unused[:5])
        open(P + 'checks/bare-author-list.txt', 'w').write('\n'.join(out) + '\n')
        print('checks/bare-author-list.txt written,', len(out) - 4, 'places')
if __name__ == '__main__':
    main()
