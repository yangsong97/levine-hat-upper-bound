#!/usr/bin/env python3
# upd_main116.py : stage 10, part 2: finding S9-1 of Verifier 2's check of stage 9 and the rule of the orchestrator that the
# paper prints no sha256 of a working note that is not in the release (it names the note by its version and its date).
import hashlib, os
P = '/home/factory-user/work/hats/paper/'
S = os.environ['HATS_FOLDER']
b = open(S + 'tao-repo/pr2-notes.md', 'rb').read()
assert b'Version 5, 10 December 2026, 21:25 UTC' in b and b'audit `hint4.c` line by line' in b
b = open(S + 'literature/summary.md', 'rb').read()
assert hashlib.sha256(b).hexdigest() == '5021ef9a2eab169896dab2044ec1b9768e90f997b9862449a2665ada6747a123' and b'version 7: 2026-12-10, 19:05 UTC' in b
buf = {}
def get(f):
    if f not in buf: buf[f] = open(P + f).read()
    return buf[f]
def rep(f, old, new, cnt=1):
    s = get(f); assert s.count(old) == cnt, (f, s.count(old), old[:90])
    buf[f] = s.replace(old, new)
# S9-1
rep('s9-status.tex', r"(its note \file{tao-repo/pr2-notes.md}, sha256 \sha{2be3bd38\ldots db24}, Section 5, item 6; a working note of the project that is not part of the release)",
    r"(its note \file{tao-repo/pr2-notes.md}, version 5 of 10 December 2026, Section 5, item 6; a working note of the project that is not part of the release)")
# rule (a): version 7 of the survey
rep('s11-credit.tex', r"Stage 8 of this paper cited version 7 (sha256 \sha{f03e2089\ldots b053}).",
    r"Stage 8 of this paper cited version 7 (of 10 December 2026, 19:05 UTC by the head of version 9).")
# rule (a), said in Section 10
rep('s10-repro.tex', r"One working document that the paper cites is of neither kind and is not released: the note \file{tao-repo/pr2-notes.md} (Section~\ref{sec:status:inputs}).",
    r"One working document that the paper cites is of neither kind and is not released: the note \file{tao-repo/pr2-notes.md} (Section~\ref{sec:status:inputs}). The paper names it by its version and its date and prints no sha256 of it, and it does the same for version 7 of the survey, which stage 8 cited; it prints no sha256 of a file of the record of the release agent either.")
for f, s in buf.items():
    assert '2be3bd38' not in s and 'f03e2089' not in s, f
    open(P + f, 'w').write(s)
print('written', sorted(buf))
