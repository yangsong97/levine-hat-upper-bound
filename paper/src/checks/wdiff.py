#!/usr/bin/env python3
# wdiff.py OLD NEW [ctx] : word-level differences with a few words of context
import sys, difflib, re
a = open(sys.argv[1]).read(); b = open(sys.argv[2]).read()
ctx = int(sys.argv[3]) if len(sys.argv) > 3 else 10
A = re.findall(r'\S+|\n', a); B = re.findall(r'\S+|\n', b)
sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
def ln(W, i): return W[:i].count('\n') + 1
n = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal': continue
    n += 1
    pre = ' '.join(x for x in A[max(0, i1 - ctx):i1] if x != '\n')
    post = ' '.join(x for x in A[i2:i2 + ctx] if x != '\n')
    old = ' '.join(x if x != '\n' else '\\n' for x in A[i1:i2]); new = ' '.join(x if x != '\n' else '\\n' for x in B[j1:j2])
    print('--- #%d %s old line %d / new line %d' % (n, tag, ln(A, i1), ln(B, j1)))
    print('   ...%s [[' % pre)
    print('   OLD: %s' % old[:int(sys.argv[4]) if len(sys.argv) > 4 else 1500])
    print('   NEW: %s' % new[:int(sys.argv[4]) if len(sys.argv) > 4 else 1500])
    print('   ]] %s...' % post)
print('changes:', n)
