#!/usr/bin/env python3
# upd_main124.py : stage 11, part 3: the box of the title page is shortened, so that the note, the box and the abstract as far as
# the displayed bound stand on the first page (the note has one sentence more since this stage, on the word "author").
P = '/home/factory-user/work/hats/paper/'
s = open(P + 'main.tex').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, old[:80]
    s = s.replace(old, new)
rep(r"Stage 10 named the author of this paper and the licence on the title page and said plainly that the author of the earlier repository \cite{Y} is the author of this paper (Sections~\ref{sec:status:inputs} and~\ref{sec:credit}). Stages 5 to 9 changed sentences on evidence, on programs, runs and files, on the state of the literature and on the release. ",
    r"Since stage 10 the title page names the author of this paper and the licence, and the paper says plainly that the earlier repository \cite{Y} is by the same author (Sections~\ref{sec:status:inputs} and~\ref{sec:credit}). ")
open(P + 'main.tex', 'w').write(s)
print('upd_main124 applied')
