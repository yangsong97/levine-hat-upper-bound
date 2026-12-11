#!/usr/bin/env python3
# upd_main83.py HH:MM : the machinery of stage 6 (the stage after stage 5): checks/mk_changes6.py, the box on the title page, README.txt,
# checks/mk_changes.py (Section 9 of changes.md).  The text of Section 9 is checks/changes-stage6-base.md (written separately).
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

# ---- checks/mk_changes6.py from checks/mk_changes5.py
s = get('checks/mk_changes5.py')
for old, new in (
 ("# checks/mk_changes5.py HH:MM : stage 5.  Writes changes-stage5-wording.md (old and new wording of every paragraph changed since\n# stage 4, by checks/sdiff.py) and checks/changes-stage5.md (Section 8 of paper/changes.md) from checks/changes-stage5-base.md.\n# The line of the final build is read from /tmp/build5.txt.",
  "# checks/mk_changes6.py HH:MM : stage 6.  Writes changes-stage6-wording.md (old and new wording of every paragraph changed since\n# stage 5, by checks/sdiff.py) and checks/changes-stage6.md (Section 9 of paper/changes.md) from checks/changes-stage6-base.md.\n# The line of the final build is read from /tmp/build6.txt."),
 ("OLD = '../paper-stage4-full'", "OLD = '../paper-stage5-full'"),
 ("out = ['# Stage 5: old and new wording of every paragraph changed since stage 4', '',", "out = ['# Stage 6: old and new wording of every paragraph changed since stage 5', '',"),
 ("by `checks/mk_changes5.py` with `checks/sdiff.py`, from the sources of stage 5 against the sources of stage 4 (`paper/paper-src.zip` of stage 4, sha256 721303b436cf9ec055ea1f682f86a0afdc7997f064844d77f48b4f788c81a1ed). `paper/changes.md`, Section 8, says why each place was changed. Appendix J is generated from the five templates `checks/aJ-tpl-0.tex` to `checks/aJ-tpl-4.tex` of the source archive,",
  "by `checks/mk_changes6.py` with `checks/sdiff.py`, from the sources of stage 6 against the sources of stage 5 (`paper/paper-src.zip` of stage 5, sha256 51df6d9ca20b429032c843d7a81e5509216dd353beae016d1274b086ad74b59b). `paper/changes.md`, Section 9, says why each place was changed. Appendix J is generated from the six templates `checks/aJ-tpl-0.tex` to `checks/aJ-tpl-5.tex` of the source archive,"),
 ("open('changes-stage5-wording.md', 'w')", "open('changes-stage6-wording.md', 'w')"),
 ("only in stage 4: %d; only in stage 5: %d;", "only in stage 5: %d; only in stage 6: %d;"),
 ("base = open('checks/changes-stage5-base.md').read()", "base = open('checks/changes-stage6-base.md').read()"),
 ("open('/tmp/build5.txt')", "open('/tmp/build6.txt')"),
 ("open('checks/changes-stage5.md', 'w').write(base)", "open('checks/changes-stage6.md', 'w').write(base)"),
 ("print('changes-stage5-wording.md', os.path.getsize('changes-stage5-wording.md'), 'bytes;', 'checks/changes-stage5.md', os.path.getsize('checks/changes-stage5.md'), 'bytes;', stmt)",
  "print('changes-stage6-wording.md', os.path.getsize('changes-stage6-wording.md'), 'bytes;', 'checks/changes-stage6.md', os.path.getsize('checks/changes-stage6.md'), 'bytes;', stmt)"),
):
    assert s.count(old) == 1, old[:70]
    s = s.replace(old, new)
assert 'stage5' not in s.replace('paper-stage5-full','') and 'stage 4' not in s and 'stage4' not in s, [m for m in re.findall(r'.{30}stage ?[45].{20}', s)]
buf['checks/mk_changes6.py'] = s

# ---- checks/mk_changes.py
F = 'checks/mk_changes.py'
rep(F, "# Changes of the paper, stage by stage (stage 1 to stage 5)", "# Changes of the paper, stage by stage (stage 1 to stage 6)")
rep(F, "out.append(open(P+'checks/changes-stage5.md').read())\n", "out.append(open(P+'checks/changes-stage5.md').read())\nout.append(open(P+'checks/changes-stage6.md').read())\n")

# ---- main.tex: the box
F = 'main.tex'
s = get(F)
i = s.index(r"\textbf{State of this draft (stage 5 of 19 November 2026, 03:31 UTC by the clock of the author's machine).}")
j = s.index(r"A mark such as \textsuperscript{\textsf{\scriptsize[R\,A.3]}} points to the list of reformulations that accompanies the paper.", i)
new = r"""\textbf{State of this draft (stage 6 of 19 November 2026, """ + T + r""" UTC by the clock of the author's machine).} \emph{Released for checking:} the whole paper. This stage is stage 5 (19 November 2026, 03:31 UTC) with the reports that arrived after it worked in. \emph{Since stage 4 no numbered statement and no proof has been changed.} For stage 5 Verifier 2 has confirmed this by a comparison of its own; for this stage it is computed by the author. Verifier 2 has checked stage 4; its verdict is ``No error and no gap in a statement or a proof of stage 4''. The proof of $\max H_4=\frac{57}{160}$ in Appendix~\ref{app:B}, which no second agent had read before stage 4, was verified by it and read separately by the structure agent, each with a run of the search by a program of its own. \emph{Changed since stage 5:} sentences on evidence, on programs, runs and files, provenance paragraphs and tables, in Sections~\ref{sec:claims} and~\ref{sec:status} and in Appendices~\ref{app:B}, \ref{app:C}, \ref{app:G} and~\ref{app:J}. They report four things. Verifier 2 has made a short check of stage 5, with one finding of wording, which is corrected. The structure agent has read the two checkers of the 1{,}306 trees of Claim~\ref{C:ladder} against the written rules, rule by rule: both implement the rules; it proves a statement of its own on what an acceptance by the designs agent's checker shows, which no second agent has read; and it names three defects of that checker, none with a false bound (Appendix~\ref{app:G}, item (L5); Section~\ref{sec:status:single}, item~\ref{it:W}). The structure agent and Verifier 2 have each written an audit of the integer ranges of its own programs. And two such audits have been read by a second agent. The file \file{paper/changes.md}, Section 9, lists every change of this stage, and \file{paper/changes-stage6-wording.md} gives the old and the new wording of each changed paragraph; Sections 7 and 8 of the first file, \file{paper/changes-stage4-wording.md} and \file{paper/changes-stage5-wording.md} do the same for stages 4 and 5. Section~\ref{sec:status} and Appendix~\ref{app:J} describe the records of the project as they stood at the times named there. """
buf[F] = s[:i] + new + s[j:]

# ---- README.txt
F = 'README.txt'
rep(F, "Stage 5 of 19 November 2026 (stage 4 with the reports on stage 4 worked in). Author: reductions agent of the project.",
       "Stage 6 of 19 November 2026 (stage 5 with the reports that arrived after it worked in). Author: reductions agent of the project.")
rep(F, "by checks/gen_aJ.py from checks/aJ-tpl-1.tex ... aJ-tpl-5.tex;", "by checks/gen_aJ.py from checks/aJ-tpl-0.tex ... aJ-tpl-5.tex;")
rep(F, """                      its Section 8 (stage 5) by checks/mk_changes5.py from checks/changes-stage5-base.md, which also
                      writes changes-stage5-wording.md (old and new wording against the sources of stage 4).
""",
"""                      its Section 8 (stage 5) by checks/mk_changes5.py from checks/changes-stage5-base.md, which also
                      writes changes-stage5-wording.md (old and new wording against the sources of stage 4);
                      its Section 9 (stage 6) by checks/mk_changes6.py from checks/changes-stage6-base.md, which also
                      writes changes-stage6-wording.md (old and new wording against the sources of stage 5).
""")
rep(F, """  diffs/      diff -u of every source file against the stage before (X.stage3.diff: against stage 3;
              X.stage4.diff: against stage 4)
""",
"""  diffs/      diff -u of every source file against the stage before (X.stage3.diff: against stage 3;
              X.stage4.diff: against stage 4; X.stage5.diff: against stage 5)
""")
rep(F, "  changes.md, changes-stage4-wording.md, changes-stage5-wording.md, reformulations.md, source-errata.md,",
       "  changes.md, changes-stage4-wording.md, changes-stage5-wording.md, changes-stage6-wording.md, reformulations.md,\n  source-errata.md,")

for f, s in buf.items():
    if f == 'checks/mk_changes5.py': continue
    open(P + f, 'w').write(s)
print('ok', sorted(f for f in buf if f != 'checks/mk_changes5.py'))
