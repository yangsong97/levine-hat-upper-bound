#!/usr/bin/env python3
# upd_main126.py : stage 11, last patch.  Places that spoke of the session or of a sub-agent of "their author", "its author" or
# "the author of the program(s)" now name the agent (order (ii) of the orchestrator on the finding S10-1); the record of the
# stage says so.  Every replacement is asserted.
import os
W = '/home/factory-user/work/hats/paper/'
def rep(f, old, new, cnt=1):
    s = open(W + f).read()
    assert s.count(old) == cnt, (f, s.count(old), old[:80])
    open(W + f, 'w').write(s.replace(old, new))
n = 0
# Appendix B, Section on max H_4: the session is that of the solvers agent (named in the sentence before)
rep('aB-inputs.tex', "are in the record of the session of their author ([GAP 2] below)",
    "are in the record of the session of the solvers agent ([GAP 2] below)"); n += 1
rep('aB-inputs.tex', "is the transcript of the session of their author; that agent extracted",
    "is the transcript of the session of the solvers agent; that agent extracted"); n += 1
# Section 7, evidence of the claim on max H_4 (the second program is the solvers agent's)
rep('s7-claims.tex', "are in the record of the session of their author (by a correction of that author of 19 November 2026; the fourth stage of this paper said here, with the earlier words of that author, that",
    "are in the record of the session of the solvers agent (by a correction of that agent of 19 November 2026; the fourth stage of this paper said here, with the earlier words of that agent, that"); n += 1
rep('s7-claims.tex', "are in the record of the session of their author; the logs that exist as files are those of the reruns by that author)",
    "are in the record of the session of the solvers agent; the logs that exist as files are those of the reruns by that agent)"); n += 1
# Section 9
rep('s9-status.tex', "their record is the transcript of the session of its author, and by reruns of that author these states",
    "their record is the transcript of the session of the solvers agent, the author of that program, and by reruns of that agent these states"); n += 1
rep('s9-status.tex', "(derived in the audit, by a sub-agent of its author; no second agent has read it)",
    "(derived in the audit, by a sub-agent of the reductions agent; no second agent has read it)"); n += 1
# Appendix G
rep('aG-trees.tex', "were derived by its author and by a sub-agent of its author; no second agent has read them",
    "were derived by the reductions agent, its author, and by a sub-agent of that agent; no second agent has read them"); n += 1
# templates of Appendix J
rep('checks/aJ-tpl-4.tex', "by a sub-agent of the author of the programs). For the trees of pair class 4",
    "by a sub-agent of the reductions agent). For the trees of pair class 4"); n += 1
rep('checks/aJ-tpl-1.tex', "The transcript is the record of the session of the author of the program. No agent",
    "The transcript is the record of the session of the solvers agent, the author of the program. No agent"); n += 1
assert n == 9
# the record of the stage
B = 'checks/changes-stage11-base.md'
rep(B, "`patches/upd_main122.py` to `upd_main125.py` of the source archive", "`patches/upd_main122.py` to `upd_main126.py` of the source archive")
rep(B, "and, in the sentence of Appendix G quoted above, the designs agent.\n",
    "and, in the sentence of Appendix G quoted above, the designs agent.\n"
    "   - Nine more places are not bare places of the count above: they spoke of the session or of a sub-agent of \"their author\", of \"its author\" or of \"the author of the program\". They name the agent now as well. \"The record of the session of their author\" and \"the transcript of the session of their author\" have become \"... of the session of the solvers agent\" (Appendix B, twice; Section 7, in the evidence of the claim on $\\max H_4$, twice, where \"that author\" after it is now \"that agent\", three times). In Section 9, \"the transcript of the session of its author, and by reruns of that author\" has become \"the transcript of the session of the solvers agent, the author of that program, and by reruns of that agent\", and \"(derived in the audit, by a sub-agent of its author\" has become \"(derived in the audit, by a sub-agent of the reductions agent\". In Appendix G, \"were derived by its author and by a sub-agent of its author\" has become \"were derived by the reductions agent, its author, and by a sub-agent of that agent\". In the templates of Appendix J, \"by a sub-agent of the author of the programs\" has become \"by a sub-agent of the reductions agent\", and \"the record of the session of the author of the program\" has become \"the record of the session of the solvers agent, the author of the program\".\n")
rep(B, "has become \"statements of the reductions agent of 18 November 2026\".\n",
    "has become \"statements of the reductions agent of 18 November 2026\". The name now stands only in the passage of Section 9.1 that reports the finding, twice, as the name that is given up.\n")
print('patch 126 applied:', n, 'replacements in the text, 3 in the record')
