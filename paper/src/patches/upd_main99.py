#!/usr/bin/env python3
# upd_main99.py : stage 8, part 3.  The box of the title page as upd_main97 wrote it was too long for the first page (it is a minipage
# and moved to page 2 as a whole).  It is shortened: the accounts of stages 6 and 7 are drawn together.  Nothing else is changed.
P = '/home/factory-user/work/hats/paper/'
s = open(P + 'main.tex').read()
a = s.index(r"\textbf{State of this draft (stage 8 of 19 November 2026, ")
e = "do the same for stages 4 to 7."
b = s.index(e, a) + len(e)
old = s[a:b]
i = old.index(r"\emph{Changed since stage 7:}")
head = old[:i]
assert head.rstrip().endswith('each with a run of the search by a program of its own.')
box = head + r"""\emph{Changed since stage 7:} sentences on evidence, on programs, runs and files, provenance paragraphs and tables, in Sections~\ref{sec:claims} and~\ref{sec:status} and in Appendices~\ref{app:B}, \ref{app:C} and~\ref{app:J}, and the two generated numbers of the manifest in Section~\ref{sec:repro}. The check of stage 7 has one finding, on wording: of a test of the two new search programs for $\max H_4$ on a table with a wrong entry, Appendix~\ref{app:B} said that each program gives the output of the right table, and one line of the output of Verifier 2's program differs. The clause is corrected, and on a remark of the check the sentences of Section~\ref{sec:claims} and of this box on what Verifier 2 had confirmed by tests are now exact. For the check Verifier 2 ran its own program on the five tables of its tests of the structure agent's program: it refuses four, among them the two that the other program lets pass with a wrong number of leaves (Claim~\ref{C:H4}). \emph{Stages 6 and 7 had worked in:} Verifier 2's short checks of stages 5 and 6; the structure agent's reading of the two checkers of the 1{,}306 trees of Claim~\ref{C:ladder} against the written rules (both implement the rules; a statement of its own on what an acceptance by the designs agent's checker shows has no second reader; Appendix~\ref{app:G}, item (L5); Section~\ref{sec:status:single}, item~\ref{it:W}); the readings of the two new search programs for $\max H_4$, each by the author of the other; two audits of integer ranges by the authors of programs, and three second readings of such audits; and, read by their authors only, the structure agent's audit of its own search program, its note on what the two programs test of their table of level 3 (with them, entries 63 to 74 of the list of errata) and an addendum of Verifier 2 to its reading of that program. The file \file{paper/changes.md}, Section 11, lists every change of this stage, and \file{paper/changes-stage8-wording.md} gives the old and the new wording of each changed paragraph; Sections 7 to 10 of the first file and the files \file{paper/changes-stage4-wording.md} to \file{paper/changes-stage7-wording.md} do the same for stages 4 to 7."""
open(P + 'main.tex', 'w').write(s[:a] + box + s[b:])
L = open(P + 'main.tex').read().split('\n')
print('box line length', len(L[13]), '(stage 7: 3386, stage 6: 2575)')
print('upd_main99 applied')
