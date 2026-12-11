#!/usr/bin/env python3
# upd_main113.py : stage 9, part 6: in the new paragraph of Section 10 the reason of exception (c) is given for the log of the
# status board, for which the record has it, and the continuations of the log are named apart.
P = '/home/factory-user/work/hats/paper/'
f = 's10-repro.tex'
s = open(P + f).read()
old = r"(c) Of the status board \file{STATUS.md} the release holds an extract, the board without its log, and it does not hold the continuations of that log (\file{STATUS-log-continued.md}, \file{STATUS-log-3.md}), because the log has passages on messages of the person who started the project and on drafts that are no part of the proof (decision of the orchestrator, 10 December 2026). Where a provenance paragraph cites an entry of the log, for a comparison or a count that the orchestrator repeated, the sentence can be checked only inside the project."
new = r"(c) Of the status board \file{STATUS.md} the release holds an extract, the board without its log, because the log has passages on messages of the person who started the project and on drafts that are no part of the proof (decision of the orchestrator, 10 December 2026). The continuations of that log (\file{STATUS-log-continued.md}, \file{STATUS-log-3.md}) are not taken into the release either. Where a provenance paragraph cites an entry of the log, for a comparison, a count or a test that the orchestrator made, the sentence can be checked only inside the project."
assert s.count(old) == 1
open(P + f, 'w').write(s.replace(old, new))
print('written', f)
