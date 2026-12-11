#!/usr/bin/env python3
# upd_main82b2.py : corrections of quotations in part b
P = '/home/factory-user/work/hats/paper/'
buf = {}
def get(f):
    if f not in buf: buf[f] = open(P + f).read()
    return buf[f]
def rep(f, old, new, cnt=1):
    s = get(f); n = s.count(old)
    assert n == cnt, (f, n, cnt, old[:90])
    buf[f] = s.replace(old, new)
F = 'aG-trees.tex'
rep(F, r"""rule (D) is the six checks of Definition~\ref{def:G:ruleD}, ``equal to the text'';""", r"""rule (D) is the six checks of Definition~\ref{def:G:ruleD} (``Equal to the text in both'' checkers);""")
rep(F, r"""and every other entry a leaf of rule (D); there is ``no fall-back to the weights''.""", r"""and every other entry a leaf of rule (D); in its words, ``No fall-back to the weights in either'' checker.""")
rep(F, r"""it finds the test of condition (N1) in line 31 of the source and counts it among the checks of rule (D) that are ``equal to the text''.""", r"""it finds the test of condition (N1) in line 31 of the source, in its comparison of rule (D) with the text, whose result is ``Equal to the text in both'' checkers.""")
rep(F, r"""Let the program be run with one file, at least one thread and a threshold $\theta=\frac{t_p}{t_q}$ with $0<t_q<2^{56}$ and $0\le t_p<2^{63}$ on a regular text""", r"""Let the program be run with one file, at least one thread and a threshold $\theta=\frac{t_p}{t_q}$ whose two numbers are written in digits, with $0<t_q<2^{56}$ and $0\le t_p<2^{63}$, on a regular text""")
rep(F, r"""In a test of the reader, the stored stream of one node, whose entry has the bound $\frac{13660}3$,""", r"""In a test of the reader, a published stream with one entry, whose bound is $\frac{13660}3$,""")
rep(F, r"""Proposition T and Lemma 5 have no second reader. For the other checkers nothing has changed.""", r"""Proposition T and Lemma 5 have no second reader. For the other checkers there is no reading against the rules by a second agent. (The designs agent read the sources of the first two checkers of Verifier 2 completely for its second reading of that agent's audit, for their limits, their thresholds and their behaviour on cut streams, and it took the statements on what an acceptance means over.)""")
rep(F, r"""and of the archive with its Python function are of 19 November 2026.""", r"""and of the archive with its Python function are of 19 November 2026, as are the rows of the other documents and archives that were written on that day; among these are the six rows that were added after the fifth stage (the second part of the structure agent's reading with its archive, the two audits and the two second readings).""")
rep(F, r"""a script of the list builders that accepts two inputs that are cut alike;""", r"""a script that builds a list of roots accepts two inputs that are cut alike and writes a shorter list;""")
for f, s in buf.items():
    open(P + f, 'w').write(s)
print('ok')
import re
t=open(P+'s7-claims.tex').read().split('\n')
for i,l in enumerate(t,1):
    if '\\begin{claim}' in l or 'Used by:' in l or 'Not covered' in l:
        print(i,len(l),l[:120].replace('\n',' '))
