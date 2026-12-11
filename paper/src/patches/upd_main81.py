#!/usr/bin/env python3
# upd_main81.py HH:MM : stage 5: the box on the title page, README.txt, the programs that write changes.md and report-b.md.
# (Three small changes were made by hand before this program and are listed in patches/upd_main81-changes.md.)
import re, sys
P = '/home/factory-user/work/hats/paper/'
T = sys.argv[1]
buf = {}
def get(f):
    if f not in buf: buf[f] = open(P + f).read()
    return buf[f]
def rep(f, old, new, cnt=1):
    s = get(f); n = s.count(old)
    assert n == cnt, (f, n, cnt, old[:90])
    buf[f] = s.replace(old, new)

# ---- the record: the description of finding 3
rep('checks/changes-stage5-base.md', """The row of Proposition TT names Claims C9 and C10 in the place of "none"; the row of the pair theorems names its claims; the lemma on the oscillation is added to two rows and to the row of the statement at 4725, the lemma of Appendix I and the proposition (LM) of Appendix C to the row of rule (TB); the two rows of the diagram name Claims C1 and C3 as well.""",
"""The row of Proposition TT names Claims C9 and C10 in the place of "none". Added to the column "rests on": the lemma on the oscillation in the row of Propositions S9a-F and S9a and in the row of the lemma at 4725; the lemma of Appendix I and the proposition (LM) of Appendix C in the row of Proposition TB1. The two rows of the diagram name Claims C1 and C3 as well.""")
rep('checks/changes-stage5-base.md', """The box "State of this draft" on the title page names stage 5.""",
"""Section 10: the number of files of the manifest (a generated number). The box "State of this draft" on the title page names stage 5 and says what the stage is.""")

# ---- main.tex: the box
F = 'main.tex'
s = get(F)
i = s.index(r"\textbf{State of this draft (stage 4 of 19 November 2026, 02:02 UTC by the clock of the author's machine).}")
j = s.index(r"A mark such as \textsuperscript{\textsf{\scriptsize[R\,A.3]}} points to the list of reformulations that accompanies the paper.", i)
new = r"""\textbf{State of this draft (stage 5 of 19 November 2026, """ + T + r""" UTC by the clock of the author's machine).} \emph{Released for checking:} the whole paper. This stage is stage 4 (19 November 2026, 02:02 UTC) with the reports on stage 4 worked in. \emph{Since stage 4 no numbered statement and no proof has been changed.} Verifier 2 has checked stage 4; its verdict is ``No error and no gap in a statement or a proof of stage 4''. The proof of $\max H_4=\frac{57}{160}$ in Appendix~\ref{app:B}, which no second agent had read before, was verified by it and read separately by the structure agent, each with a run of the search by a program of its own. \emph{Changed since stage 4:} sentences on evidence, on programs, runs and files, provenance paragraphs and tables, in Sections~\ref{sec:claims} to~\ref{sec:credit} and in Appendices~\ref{app:B}, \ref{app:C}, \ref{app:E}, F2, \ref{app:G} and~\ref{app:J}. They answer the findings of these two reports and of the audits and readings of three authors of programs. One of them is an error of a source that stage 4 had quoted: the runs of 11 November 2026 of the second program behind Claim~\ref{C:H4} were made by earlier states of its source, and their commands and outputs are on record (Appendix~\ref{app:J}, Section~\ref{sec:J:C1}). The file \file{paper/changes.md}, Section 8, lists every change of this stage, and \file{paper/changes-stage5-wording.md} gives the old and the new wording of each changed paragraph; Section 7 of the first file and \file{paper/changes-stage4-wording.md} do the same for stage 4. Section~\ref{sec:status} and Appendix~\ref{app:J} describe the records of the project as they stood at the times named there. """
buf[F] = s[:i] + new + s[j:]

# ---- README.txt
F = 'README.txt'
rep(F, "Stage 4 of 19 November 2026. Author: reductions agent of the project.", "Stage 5 of 19 November 2026 (stage 4 with the reports on stage 4 worked in). Author: reductions agent of the project.")
rep(F, """  changes.md          by checks/mk_changes.py; its Section 7 (stage 4) by checks/mk_changes4.py from
                      checks/changes-stage4-base.md; changes-stage4-wording.md by the same program with checks/sdiff.py.""",
"""  changes.md          by checks/mk_changes.py; its Section 7 (stage 4) by checks/mk_changes4.py from
                      checks/changes-stage4-base.md; changes-stage4-wording.md by the same program with checks/sdiff.py;
                      its Section 8 (stage 5) by checks/mk_changes5.py from checks/changes-stage5-base.md, which also
                      writes changes-stage5-wording.md (old and new wording against the sources of stage 4).
  report-b.md         (file paper/report-b.md of the folder) by checks/mk_report_b.py.""")
rep(F, """  checks/d4_build_logs.py               the field "coupled=" in the shard logs of the three builds of the level-4 list""",
"""  checks/d4_build_logs.py               the field "coupled=" in the shard logs of the three builds of the level-4 list
  checks/d4search_states_transcript.py  the states of d4search.cpp of 11 November in the copy of the transcript of the
                                        solvers agent's session (output checks/d4search_states_transcript.out; the copy
                                        is outside the folder of documents and grows with the session)""")
rep(F, """  diffs/      diff -u of every source file against the stage before (X.stage3.diff: against stage 3)""",
       """  diffs/      diff -u of every source file against the stage before (X.stage3.diff: against stage 3;
              X.stage4.diff: against stage 4)""")
rep(F, """  changes.md, changes-stage4-wording.md, reformulations.md, source-errata.md, s0-table.md, outline.md,
  stage4a-appendixB.zip (Appendix B as published ahead of stage 4), reviews.zip, checks/.""",
"""  changes.md, changes-stage4-wording.md, changes-stage5-wording.md, reformulations.md, source-errata.md,
  report-b.md, s0-table.md, outline.md, stage4a-appendixB.zip (Appendix B as published ahead of stage 4),
  reviews.zip, checks/.""")

# ---- mk_changes.py: Section 8
F = 'checks/mk_changes.py'
rep(F, "# Changes of the paper, stage by stage (stage 1 to stage 4)", "# Changes of the paper, stage by stage (stage 1 to stage 5)")
rep(F, "out.append(open(P+'checks/changes-stage4.md').read())", "out.append(open(P+'checks/changes-stage4.md').read())\nout.append(open(P+'checks/changes-stage5.md').read())")

# ---- mk_report_b.py
F = 'checks/mk_report_b.py'
rep(F, "# mk_report_b.py HH:MM : writes paper/report-b.md from the published files of stage 4 and the sources", "# mk_report_b.py HH:MM : writes paper/report-b.md from the published files of stage 5 and the sources")
rep(F, "'paper/changes-stage4-wording.md', 'paper/reformulations.md',", "'paper/changes-stage4-wording.md', 'paper/changes-stage5-wording.md', 'paper/reformulations.md',")
rep(F, "This report belongs to stage 4 of `paper/`, in which every part of the paper is released.", "This report belongs to stage 5 of `paper/`, which is stage 4 with the reports on stage 4 worked in; every part of the paper is released.")
rep(F, """"Ordered, not there" means the check of stage 4 by Verifier 2, which is ordered and not yet in the folder. "Read by the author of the program only" means a reading on the author\\'s side and no second agent.""",
       """No row begins "Ordered, not there" any more: the check of stage 4 by Verifier 2 exists (`verification2/paper-stage4a-check.md` and `verification2/paper-stage4-check.md`). "Read by the author of the program only" means a reading on the author\\'s side and no second agent.""")
rep(F, """The single most important item: the proof of the proposition on the search $\\\\mathcal A_4(L)$ (Appendix B, the proof of $\\\\max H_4=\\\\frac{57}{160}$), on which Theorems R, P and W2$_7$ rest, has been read by no second agent; it was published ahead (`paper/stage4a-appendixB.zip`) for that reading.""",
       """The item that report (b) of stage 4 named as the most important is closed: the proof of the proposition on the search $\\\\mathcal A_4(L)$ (Appendix B, the proof of $\\\\max H_4=\\\\frac{57}{160}$), on which Theorems R, P and W2$_7$ rest, was verified as a proof by Verifier 2, which also ran the search to its end with a program of its own (`verification2/paper-stage4a-check.md`), and it was read separately by the structure agent, with a further program (`structure/paper-appendixB-H4-reading.md`). What is missing for that input now, in the words of Section 9 of the paper: no agent other than their authors has read these two programs; no second agent has read the literature agent\\'s search program as an implementation of the search; no run on a machine of another type is recorded; and there is no check outside the project.""")
rep(F, "Places are lines of the source files of stage 4.", "Places are lines of the source files of stage 5.")
rep(F, """ ('F2', '3'): 'narrowed, not closed: nobody has compared the member `logs_step4.txt` of the present `structure/theorem-R-nodes.zip` (fffeaf23...701a; member 8cfdd106...6bd1) with the same member of the archive 0307e2ce...cbe1 that the note of Verifier 2 names',""",
       """ ('F2', '3'): 'closed up to a limit: Verifier 2 compared the member `logs_step4.txt` of the present `structure/theorem-R-nodes.zip` (member 8cfdd106...6bd1) with the same member of the earlier state that its note names: the same sha256; it holds the unpacked directory of the earlier state and not the archive 0307e2ce...cbe1 itself',""")
for f, s in buf.items(): open(P + f, 'w').write(s)
print('upd81 written:', ', '.join(sorted(buf)))
