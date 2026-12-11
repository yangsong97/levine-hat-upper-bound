#!/usr/bin/env python3
# upd_main118.py : stage 10, part 4: the line of authors and the licence (decisions of the person who started the project,
# 10 December 2026, passed on by the orchestrator), and what follows from a named author for the wording:
#  (1) the agent that wrote the paper, which the text called "the author of this paper", is now "the writer of this paper"
#      (28 places), and "the author of this appendix" is "the writer of this appendix" (11 places);
#  (2) the relation to the earlier repository [Y] is said plainly: its author is the author of this paper;
#  (3) the note on the title page says that the named author started and directed the project and has not verified the proofs.
import glob, os, re
P = '/home/factory-user/work/hats/paper/'
buf = {}
def get(f):
    if f not in buf: buf[f] = open(P + f).read()
    return buf[f]
def rep(f, old, new, cnt=1):
    s = get(f); assert s.count(old) == cnt, (f, s.count(old), old[:90])
    buf[f] = s.replace(old, new)
files = [os.path.relpath(f, P) for f in sorted(glob.glob(P + '*.tex')) if not os.path.basename(f).startswith(('standalone', 'aJ-computations')) and os.path.basename(f) != 'aJ-docs.tex'] + \
        [os.path.relpath(f, P) for f in sorted(glob.glob(P + 'checks/aJ-tpl-*.tex'))]
# ---- (1) the writer of the paper
n = {'author of this paper': 0, 'author of the paper': 0, 'author of this appendix': 0}
for f in files:
    s = get(f)
    for old in n:
        k = s.count(old); n[old] += k
        s = s.replace(old, old.replace('author', 'writer'))
    buf[f] = s
assert n == {'author of this paper': 17, 'author of the paper': 11, 'author of this appendix': 11}, n
f = 's9-status.tex'
rep(f, r"Nothing that a sub-agent of the author did is counted in this paper as a check by a second agent.",
    r"Nothing that a sub-agent of the writer of the paper did is counted in this paper as a check by a second agent.")
rep(f, r"which were compared with the audit by a sub-agent of the author and then read again by the author (19 November 2026).",
    r"which were compared with the audit by a sub-agent of the writer of the paper and then read again by the writer (19 November 2026).")
rep(f, r"read on \STD{} at \STT{} UTC by the clock of the author's machine, sha256 \STSHA)",
    r"read on \STD{} at \STT{} UTC by the clock of the machine of the writer of the paper, sha256 \STSHA)")
rep(f, r"They are the author's (no mark in the text).", r"They are the writer's (no mark in the text).")
# ---- the title page
f = 'main.tex'
rep(f, r"\newcommand{\PaperAuthors}{[authors: to be decided]}", r"\newcommand{\PaperAuthors}{Yang Song, with AI assistance (Factory Droid)}")
rep(f, r"The text, the proofs and the programs behind this paper were produced by AI agents in a Factory workstream. The proofs and the computations were checked",
    r"The text, the proofs and the programs behind this paper were produced by AI agents in a Factory workstream. The author named above started and directed the project and has not verified the proofs. The proofs and the computations were checked")
rep(f, r"Section~\ref{sec:status} says exactly what was checked and what a reader has to trust.",
    r"Section~\ref{sec:status} says exactly what was checked and what a reader has to trust. Where the text says \emph{we} or \emph{the writer of the paper} of a reading, a computation or a look-up, an AI agent did it. Licence of this paper: CC BY 4.0 (Section~\ref{sec:repro}).")
# ---- Section 9.1
f = 's9-status.tex'
rep(f, r"agents called here by their roles (reductions, structure, solvers, designs, literature, and two verifiers).",
    r"agents called here by their roles (reductions, structure, solvers, designs, literature, and two verifiers). The author of this paper started and directed the project and has not verified the proofs; the agent that wrote the text, the reductions agent, is called the writer of the paper.")
# ---- (2) the earlier repository
rep(f, r"By the statement of the person who started this project, that person is its author; the project has not verified this in another way (Section~\ref{sec:credit}). So the audit",
    r"Its author is the author of this paper, who started and directed this project (the author's own statement; Section~\ref{sec:credit}). So the audit")
f = 's11-credit.tex'
rep(f, r"By the statement of the person who started this project, that person is the author of \cite{Y}; the project has not verified this in another way. A public record agrees with the statement and is not a proof of it: three pull requests",
    r"The author of \cite{Y} is the author of this paper, who started and directed the project in which the paper was written. This is the author's own statement; the agents of the project have not verified it in another way, and a public record agrees with it: three pull requests")
f = 'aB-inputs.tex'
rep(f, r"and (A) and (C) are by two agents of this project (on the relation of the project to the author of that repository see Section~\ref{sec:credit});",
    r"and (A) and (C) are by two agents of this project, which the author of that repository, who is the author of this paper, started and directed (Section~\ref{sec:credit});")
f = 's1-intro.tex'
rep(f, r"were claimed in November 2026 in an earlier public repository \cite{Y} that has not been reviewed;",
    r"were claimed in November 2026 in an earlier public repository of the author of this paper \cite{Y}, which has not been reviewed;")
# ---- Section 10
f = 's10-repro.tex'
rep(f, r"because the log has passages on messages of the person who started the project and on drafts that are no part of the proof",
    r"because the log has passages on messages of the author of this paper to the project and on drafts that are no part of the proof")
rep(f, r"and a later build states its own counts in its records. Section~\ref{sec:J:manifest} has the details.",
    r"and a later build states its own counts in its records. Section~\ref{sec:J:manifest} has the details. The release is to be published as the repository \texttt{yangsong97/levine-hat-upper-bound} on GitHub. By the decision of the author of 10 December 2026, this paper and the reports and data of the release are under the licence Creative Commons Attribution 4.0 International (CC BY 4.0), and the programs are under the MIT licence.")
# ---- records
f = 'README.txt'
rep(f, "Author: reductions agent of the project.",
    "Written by the reductions agent of the project, an AI agent (in the paper since\nstage 10: the writer of the paper). The author named on the title page since stage 10 is the person who started and\ndirected the project. In the records of stages 1 to 9 (changes.md, the wording files, the notes, diffs/, patches/)\n\"the author of the paper\" and \"the author\" of a change or of a check mean the reductions agent.")
f = 'checks/j16_not_in_release.py'
rep(f, "'# reductions agent (the author of the paper).  Sub-agent task: none.',", "'# reductions agent (the writer of the paper).  Sub-agent task: none.',")
f = 'checks/mk_changes.py'
rep(f, "Owner: reductions agent. State: {T} UTC, {D}, by the machine clock of the reductions agent. This file lists every change",
    "Owner: reductions agent. State: {T} UTC, {D}, by the machine clock of the reductions agent. Since stage 10 the title page of the paper names a person as its author, and the paper calls the agent that wrote it, the reductions agent, the writer of the paper. Sections 1 to 12 of this file are records of the stages before: there \"the author of the paper\", \"the author\" of a change or of a check and \"the author's machine\" mean that agent. This file lists every change")
f = 'checks/source-errata.src.md'
rep(f, "Owner: reductions agent. State: {TIME} UTC, {DATE}, by the machine clock of the reductions agent. Published with every stage of `paper/`.",
    "Owner: reductions agent. State: {TIME} UTC, {DATE}, by the machine clock of the reductions agent. Published with every stage of `paper/`. In this list \"the author of the paper\", \"me\" and \"I\" mean the reductions agent, the AI agent that wrote the paper; since stage 10 the paper names a person as its author and calls that agent the writer of the paper.")
rep(f, "**Count: 75 numbers, 73 errata.** Numbers 36 and 37 are withdrawn and keep their numbers. **This is version 12 of the list. Changes against version 11** (of 10 December 2026, 20:17 UTC; 74 numbers, 72 errata): new: no. 75",
    "**Count: 75 numbers, 73 errata.** Numbers 36 and 37 are withdrawn and keep their numbers. **This is version 13 of the list. Changes against version 12** (of 10 December 2026, 21:34 UTC; 75 numbers, 73 errata): no entry is changed; one sentence is added to the first paragraph of the list, on who \"the author of the paper\" is in it. **Changes of version 12 against version 11** (of 10 December 2026, 20:17 UTC; 74 numbers, 72 errata): new: no. 75")
for f, s in buf.items():
    if s != open(P + f).read(): open(P + f, 'w').write(s)
print('written', sorted(f for f in buf))
