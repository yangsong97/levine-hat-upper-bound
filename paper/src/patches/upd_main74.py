#!/usr/bin/env python3
# upd_main74.py : Verifier 2's check of stage 4a, the places outside Appendix B (s7, s9, aG, Appendix J template 1, list of sources).
import re
P = '/home/factory-user/work/hats/paper/'
buf = {}
def get(f):
    if f not in buf: buf[f] = open(P + f).read()
    return buf[f]
def rep(f, old, new, cnt=1):
    s = get(f); n = s.count(old)
    assert n == cnt, (f, n, cnt, old[:90])
    buf[f] = s.replace(old, new)
def repline(f, prefix, suffix, new):
    L = get(f).split('\n')
    hit = [i for i, l in enumerate(L) if l.startswith(prefix)]
    assert len(hit) == 1, (f, len(hit), prefix[:60])
    assert L[hit[0]].endswith(suffix), (f, L[hit[0]][-160:])
    L[hit[0]] = new
    buf[f] = '\n'.join(L)

# ------------------------------------------------------------------ Section 7, Claim C1
F = 's7-claims.tex'
rep(F, r"""No second agent had written a report on that derivation itself when this paper was drafted (Section~\ref{sec:status:inputs}).""",
r"""No second agent had written a report on that derivation itself when this paper was drafted. Since 19 November 2026 there is one, on the proof as it is printed in Appendix~\ref{app:B}: Verifier 2 derived the proof again (its verdict: ``VERIFIED as a proof. No error and no gap.'') and ran the search to its end with a program of its own, written from the definition in Appendix~\ref{app:B}, on its own table of level 3 and its own list of roots. Its log states 93 roots, 6{,}791{,}056{,}166 placements tried, which is the number that the literature agent's program calls nodes, 16{,}671{,}664 leaves, and the best leaf with exactly $\frac{57}{160}$, on the same 832 leaves; a run of it at a floor below the maximum shows that these 832 leaves represent all optimal partitions (Section~\ref{sec:status:inputs}; Appendix~\ref{app:B}, Section~\ref{sec:B:H4}). No agent but its author has read that program.""")
rep(F, r"""\emph{Not covered:} a second agent's report on the written proof; Verifier 2's audit of the project's overview did not examine this input, and its verdicts on the later theorems are given this value (caveat (v) of Section~\ref{sec:status});""",
r"""\emph{Not covered:} a reading of Verifier 2's search program by another agent, and a reading of the literature agent's search program as an implementation of the search by a second agent (until 19 November 2026 this list began with a second agent's report on the written proof, which exists now); Verifier 2's audit of the project's overview did not examine this input, and its verdicts on the later theorems are given this value (caveat (v) of Section~\ref{sec:status}; its check of 19 November 2026 is another report);""")
rep(F, r"""(against this stand the 4 threads and the node count in the stored log and the new computation of the root file, which is by the author and not by a second agent)""",
r"""(against this stand the 4 threads and the node count in the stored log, the new computation of the root file, which is by the author and not by a second agent, and, since 19 November 2026, Verifier 2's own computation of the 93 roots and its own run with the same numbers of nodes and leaves)""")

# ------------------------------------------------------------------ Section 9
F = 's9-status.tex'
rep(F, r"""statements that were written out or assembled for this paper, and the written proof behind Claim~\ref{C:H4}. They are listed""",
r"""statements that were written out or assembled for this paper, and, until 19 November 2026, the written proof behind Claim~\ref{C:H4}. They are listed""")
rep(F, r"""it relied on $\max H_4=\frac{57}{160}$ (Claim~\ref{C:H4}), which it has checked in no report, and on statements""",
r"""it relied on $\max H_4=\frac{57}{160}$ (Claim~\ref{C:H4}), which it had checked in no report at that time, and on statements""")
rep(F, r"""Sections~\ref{sec:claims} to~\ref{sec:outlook} and Appendices~\ref{app:B}, \ref{app:C} and~\ref{app:J} have not been checked by Verifier 2.""",
r"""Of the fourth stage, Verifier 2 has checked the first three sections of Appendix~\ref{app:B}, which were given out ahead of the stage (\file{verification2/paper-stage4a-check.md}, 19 November 2026, sha256 \sha{b685e6b5\ldots 324f}). Its verdicts: the four lemmas, Definition~\ref{def:B:A4}, Proposition~\ref{prop:B:A4} and its proof are ``VERIFIED as a proof'', the proposition and its proof with the words ``No error and no gap''; Computations~\ref{comp:B:d3} and~\ref{comp:H4} are ``VERIFIED by my own computation''. It computed the table of level 3 and its orbits again and ran the search of level 4 to its end with a program that it wrote from the definition in this paper. This is the first report of a second agent on the written proof behind Claim~\ref{C:H4}. Its limits, as it states them: no one else has read its two programs; it did not read or run the programs of the literature agent or of the solvers agent; and for the lemmas of Appendix~\ref{app:A} that the proof uses it relied on its check of the first stage. Its four remarks concern the wording of sentences on evidence and are worked into this version. The rest of Appendix~\ref{app:B}, Appendices~\ref{app:C} and~\ref{app:J} and Sections~\ref{sec:claims} to~\ref{sec:outlook} have not been checked by Verifier 2.""")
rep(F, r"""\item \emph{Two inputs.} The verdicts of Verifier 2 on the theory are given $\max H_4=\frac{57}{160}$ and $\max H_5\le\frac{17}{48}$ (Section~\ref{sec:status:inputs}).""",
r"""\item \emph{Two inputs.} The verdicts of Verifier 2 on the theory are given $\max H_4=\frac{57}{160}$ and $\max H_5\le\frac{17}{48}$ (Section~\ref{sec:status:inputs}). Since 19 November 2026 the first of the two has a report of Verifier 2 of its own (the proof derived again, the search run with a program of its own); the verdicts on the theory were written before it.""")
rep(F, r"""\textbf{What is missing:} when this paper was drafted, no second agent had written a report on the written proof of the method itself. Two agents re-derived the proofs of a neighbouring document, which uses the same normalisation of the roots; that is not the same thing. Appendix~\ref{app:B} carries the complete proof so that it can be checked as a first reading.""",
r"""\textbf{What was missing until 19 November 2026:} when this paper was drafted, no second agent had written a report on the written proof of the method itself. Two agents had re-derived the proofs of a neighbouring document, which uses the same normalisation of the roots; that is not the same thing. Appendix~\ref{app:B} carries the complete proof so that it could be checked as a first reading. \textbf{That check exists now.} Verifier 2 derived the proof again and found no error and no gap, and it ran the search to its end with a third program, which it wrote from the definition in Appendix~\ref{app:B}, on its own table of level 3 and its own list of the 93 roots: the same maximum, the same numbers of nodes and of leaves and the same 832 best leaves as the literature agent's program. A further run of it, at a floor below the maximum, shows that these 832 leaves represent all optimal partitions (Appendix~\ref{app:B}, Section~\ref{sec:B:H4}). \textbf{What is missing now:} no agent other than its author has read that third program; no second agent has read the literature agent's search program as an implementation of the search; no run on a machine of another type is recorded; and there is no check outside the project.""")
rep(F, r"""The verdicts of Verifier 2 on the theorems of this paper are given the two values. No check outside the project exists.""",
r"""The verdicts of Verifier 2 on the theorems of this paper are given the two values; its check of $\max H_4=\frac{57}{160}$ of 19 November 2026, named in the first item, is another report and came after them. No check outside the project exists.""")
rep(F, r"""The table has 103 rows.""", r"""The table has 104 rows.""")
rep(F, r"""and stage 4 (Appendices~\ref{app:B}, \ref{app:C}, \ref{app:J} and Sections~\ref{sec:claims} to~\ref{sec:outlook}), whose report did not exist.""",
r"""and stage 4 (Appendices~\ref{app:B}, \ref{app:C}, \ref{app:J} and Sections~\ref{sec:claims} to~\ref{sec:outlook}), of which one part has a report, the first three sections of Appendix~\ref{app:B} (since 19 November 2026, 02:14 UTC by the head of the report), and the rest had none.""")
rep(F, r"""its check of stage 3, \file{verification2/paper-stage3-check.md} (\sha{7a70aafb\ldots 822c});""",
r"""its check of stage 3, \file{verification2/paper-stage3-check.md} (\sha{7a70aafb\ldots 822c}); its check of the first three sections of Appendix~\ref{app:B}, \file{verification2/paper-stage4a-check.md} (\sha{b685e6b5\ldots 324f});""")
rep(F, r"""It relied on Computation~\ref{comp:H4}, which Verifier 2 has checked in no report, and on Theorem~\ref{thm:R}""",
r"""It relied on Computation~\ref{comp:H4}, which Verifier 2 had checked in no report at that time and has verified since (the first row of Appendix~\ref{app:B} below), and on Theorem~\ref{thm:R}""")
rep(F, r"""And it did not compare the sentences on reports of other agents with those reports.
""",
r"""And it did not compare the sentences on reports of other agents with those reports. Verifier 2's check of the first three sections of Appendix~\ref{app:B} read lines 30 to 194 of the source file of that appendix as it was given out on 19 November 2026 ahead of stage 4. By a comparison made for this paper the numbered statements and the proofs of these lines are unchanged since; the changes are in the paragraphs on evidence and in the provenance paragraphs, which now report that check. Where a row of Appendix~\ref{app:B} says ``Verified'', its limits apply: no agent but Verifier 2 has read the two programs of that check, and it did not read or run the programs of the literature agent or of the solvers agent.
""")
# rows of the table of 9.6
repline(F, r"""Definition~\ref{def:B:A4}; Proposition~\ref{prop:B:A4}: the method behind Computation~\ref{comp:H4} and Claim~\ref{C:H4}&""",
 r"""(the orchestrator's record of 18 November 2026), with stage 4.\\""",
 r"""Definition~\ref{def:B:A4}; Proposition~\ref{prop:B:A4}: the method behind Computation~\ref{comp:H4} and Claim~\ref{C:H4}&The written proof that the level-4 search proves $\max H_4=\frac{57}{160}$ for all partitions. Its source is a derivation of the literature agent, on which no second agent of the project had reported before 19 November 2026. Here the search is stated as an algorithm with its root list as an input and with its two rules for every node (the source states the claim for the program), and the normalisation is written in two steps. A reader of Appendix~\ref{app:B} (a sub-agent of the author of the paper) read the proof step by step, found it complete and correct, and compared the same search one level lower with a complete enumeration of all 190{,}899{,}322 partitions of level 3 at two floors, with equal results. That is a first reading, not a verifying report.&\emph{Verified:} \file{verification2/paper-stage4a-check.md} (Sections 4 and 5: the definition, the proposition and its proof ``VERIFIED as a proof. No error and no gap.''; the search run to its end by a program that Verifier 2 wrote from the definition, on its own table and root list, with the numbers of the run of the claim; no agent but its author has read that program, and it did not read or run the programs of the literature agent).\\""")
rep(F, r"""%ROW B2 :: lem:B:avg lem:B:sym lem:B:placed lem:B:cut lem:B:phi :: 0
""", r"""%ROW B2 :: lem:B:avg lem:B:sym lem:B:placed :: 0
""")
repline(F, r"""Lemmas~\ref{lem:B:avg}, \ref{lem:B:sym}, \ref{lem:B:placed}, \ref{lem:B:cut}; Lemma~\ref{lem:B:phi}(a), (b)&""",
 r"""&\emph{Ordered, not there:} Verifier 2's check of stage 4.\\""",
 r"""Lemmas~\ref{lem:B:avg}, \ref{lem:B:sym}, \ref{lem:B:placed}&Lemma~\ref{lem:B:sym} is written with transports, and its parts (b) and (c) are stated for every level; the sources state part (a) for the values of the hyperplanes only. The other two have no named counterpart in the sources and state what the sources use: the hyperplane average with its constants (in the notes of the writer only), and that the blocks of a node are not united in a completion.&\emph{Verified:} \file{verification2/paper-stage4a-check.md} (Section 2: each ``VERIFIED as a proof'', Lemma~\ref{lem:B:avg} given Lemma~\ref{lem:L5}; the constants, and parts (a) to (c) of Lemma~\ref{lem:B:sym} at level 4 on the whole group, also computed).\\
%ROW B2b :: lem:B:cut lem:B:phi :: 0
Lemma~\ref{lem:B:cut}; Lemma~\ref{lem:B:phi}(a), (b)&They have no named counterpart in the sources and state what the sources use: that a cut of a complete list is complete, and identities between $\Phi$, $H_d$ and $N$ (in the notes of the writer only).&\emph{Ordered, not there:} Verifier 2's check of stage 4.\\""")
repline(F, r"""Computation~\ref{comp:B:d3}(c), the bound 81920&""",
 r"""&\emph{Ordered, not there:} Verifier 2's check of stage 4.\\""",
 r"""Computation~\ref{comp:B:d3}(c), the bound 81920&Until 19 November 2026 the count of 93 orbits was from the literature agent's programs only. A reader of Appendix~\ref{app:B} counted the 93 orbits and the 181{,}104 partitions for this paper; no further agent has read the reader's program.&\emph{Verified:} \file{verification2/paper-stage4a-check.md} (Section 3: the 93 orbits with 181{,}104 partitions and the 3{,}608 orbits with 8{,}499{,}884 partitions computed from the group with a program of Verifier 2; its 93 representatives are the 93 lines of the root file of the run).\\""")
rep(F, r"""computed for 1{,}382{,}400 class labels without a deviation; given Computation~\ref{comp:H4}, which it did not check).\\""",
r"""computed for 1{,}382{,}400 class labels without a deviation; given Computation~\ref{comp:H4}, which it did not check there and has verified since, in the report of the first row of Appendix~\ref{app:B}).\\""")

# ------------------------------------------------------------------ Appendix G
F = 'aG-trees.tex'
rep(F, r"""(``not checked by me in any report'')""",
r"""(``not checked by me in any report''; Verifier 2 has verified it since, on 19 November 2026, in its check of the first sections of Appendix~\ref{app:B}, Section~\ref{sec:B:H4})""")
rep(F, r"""(not checked by me)''). Its standing is described in Appendix~\ref{app:B}.""",
r"""(not checked by me)''). Its standing is described in Appendix~\ref{app:B}. Since 19 November 2026 a report of Verifier 2 verifies it: the proof of the method derived again, and the search run to its end with a program of its own (Section~\ref{sec:B:H4}).""")

# ------------------------------------------------------------------ Appendix J, template 1 (Claim C1)
F = 'checks/aJ-tpl-1.tex'
rep(F, r"""with the logs and outputs of \path{solvers/c1-d4search-rerun.zip} (Table~\ref{tab:J:C1}).

\paragraph{Producer.} The literature agent's programs \texttt{d3table}, \texttt{d3orbits} and \texttt{d4bb}""",
r"""with the logs and outputs of \path{solvers/c1-d4search-rerun.zip} (Table~\ref{tab:J:C1}); \path{verification2/paper-stage4a-check.md}, Sections 1, 3, 5, 6, 9 and 10, with the logs of \path{verification2/paper-stage4a-check.zip} (Table~\ref{tab:J:C1}).

\paragraph{Producer.} The literature agent's programs \texttt{d3table}, \texttt{d3orbits} and \texttt{d4bb}""")
rep(F, r"""(93 roots, ``6.79 B'' nodes, 16{,}671{,}664 leaves). No acceptance script reads these logs.""",
r"""(93 roots, ``6.79 B'' nodes, 16{,}671{,}664 leaves). Since 19 November there are also the numbers of a program of Verifier 2, which are the same (paragraph ``The search run by a second agent'' below). No acceptance script reads these logs.""")
rep(F, r"""What it read of the list builder and of the second engine is given in Sections~\ref{sec:J:C3} and~\ref{sec:J:C4}.
""",
r"""What it read of the list builder and of the second engine is given in Sections~\ref{sec:J:C3} and~\ref{sec:J:C4}.

\paragraph{The search run by a second agent with a program of its own} (\path{verification2/paper-stage4a-check.md}, 19 November, by Verifier 2; the logs named here are members of \path{verification2/paper-stage4a-check.zip}, Table~\ref{tab:J:C1}, and were read for this appendix; a computation by a second agent, not repeated for this appendix). Programs: \texttt{d3own} (the table of level 3, written on 12 November) and \texttt{h4own} (219 lines, written on 19 November from Definition~\ref{def:B:A4}; it builds the root list from the group and runs the search). Build, by the member \texttt{BUILD.txt}: \texttt{g++} 13.3.0 with \texttt{-O3 -march=native -fopenmp}, on a machine with 4 cores; the file gives the sha256 of the sources, of the binaries and of the table. The commands of the table and of the run of the claim, by the same file: \texttt{d3own d3own\_today.bin 4} and \texttt{h4own d3own.bin 72 own 4 run\_L72\_own}. Fields of \texttt{run\_L72\_own.log}: ``roots 93, root nodes discarded by (ii): 0''; ``tasks (nodes kept after 3 outside labels): 19953; threads 4''; ``children generated (placements tried) 6791056166 = discarded by (i) 9057802 + discarded by (ii) 5926748016 + kept 855250348''; ``leaves (complete partitions not discarded) 16671664''; ``different values Nt among the leaves 242''; ``largest Nt among the leaves 11475615744, on 832 leaves''; 0 leaves against the hyperplane average; 17110 leaves whose 15 values of the hyperplanes were computed again from the definition, 0 different from the table; the last line begins ``RESULT: the search ended''. These are the numbers of roots, tasks, nodes and leaves of \path{logs/d4_L72.log} in the paragraph ``Fields of the stored logs''. The other runs, by their logs and \texttt{BUILD.txt}: the parameter 40 (13 roots, 2{,}699 tasks, 17{,}984{,}631 children generated, 6{,}728 leaves; 6 s); the parameter 56 (14 roots, 3{,}285 tasks, 343{,}525{,}627 children generated, 530{,}680 leaves; 8 s); the parameter 72 with the first 93 lines of the literature agent's root file (the numbers of the run with its own roots; 65 s); and the parameter 73 with 3 threads (93 roots, 20{,}012 tasks, 8{,}292{,}754{,}224 children generated, 20{,}959{,}072 leaves, 258 different values, the largest again 11{,}475{,}615{,}744 on 832 leaves; about 95 s). The log \texttt{compare\_lit.log} of its comparison with the stored logs and data of \texttt{d4bb} ends with ``RESULT: ALL EQUAL''. The log \texttt{orb4\_L72.log} ends with ``RESULT: 832 lines in 11 orbits under G\_4; partitions in these orbits: 250880''. The log \texttt{roots\_L139.log} states 8499884 partitions with the root condition in 3608 orbits. The log \texttt{d3own\_today.log} states 190899322 partitions, ``unset 0'', 27 s, and for the table the sha256 of the table of 12 November, which is that of the literature agent's table by \path{verification2/d4list-source-check.md}. No acceptance script reads these logs. By the report (Section 5.1) the program prints its line ``RESULT'' only after its counters add up and all tasks are done, and by \texttt{degenerate.log} it refused 18 degenerate inputs. By the report no agent but Verifier 2 has read these programs, and Verifier 2 read or ran no program of the literature agent or of the solvers agent.
""")
rep(F, r"""whose table file has the sha256 of the literature agent's by \path{verification2/d4list-source-check.md}, Sections 5.1 and 5.2.""",
r"""whose table file has the sha256 of the literature agent's by \path{verification2/d4list-source-check.md}, Sections 5.1 and 5.2; on 19 November Verifier 2 ran \texttt{d3own} again and computed the orbits of level 3 from the group with its program \texttt{h4own}, 93 orbits with 181{,}104 partitions for the run of the claim (paragraph ``The search run by a second agent'' above).""")
rep(F, r"""M verification2/d4list-source-check-code.zip :: d3own.log | its log
""",
r"""M verification2/d4list-source-check-code.zip :: d3own.log | its log
F verification2/paper-stage4a-check.md | Verifier 2's check of the proof of this claim, with its own computation (19 November)
F verification2/paper-stage4a-check.zip | its programs, scripts, logs, root lists, lists of values and best leaves
M verification2/paper-stage4a-check.zip :: BUILD.txt | compiler, commands, times, sha256 of sources, binaries and table
M verification2/paper-stage4a-check.zip :: h4own.cpp | its program: the root list from the group, and the search
M verification2/paper-stage4a-check.zip :: d3own_today.log | log of its table program, run again on 19 November
M verification2/paper-stage4a-check.zip :: run_L72_own.log | log of its run with the parameter 72 and its own roots
M verification2/paper-stage4a-check.zip :: run_L72_file.log | log of its run with the parameter 72 and the 93 lines of the literature agent's root file
M verification2/paper-stage4a-check.zip :: run_L73_own.log | log of its run with the parameter 73
M verification2/paper-stage4a-check.zip :: run_L40_own.log | log of its run with the parameter 40
M verification2/paper-stage4a-check.zip :: run_L56_own.log | log of its run with the parameter 56
M verification2/paper-stage4a-check.zip :: roots_L139.log | the orbits of level 3 for the root file of the list builder of Claim~\ref{C:d4}
M verification2/paper-stage4a-check.zip :: compare_lit.log | its comparison with the stored logs and data of \texttt{d4bb}
M verification2/paper-stage4a-check.zip :: orb4_L72.log | the orbits of the 832 best leaves under $G_4$
M verification2/paper-stage4a-check.zip :: planted_L73.log | its test of completeness on the orbits of the optimal partitions
M verification2/paper-stage4a-check.zip :: degenerate.log | its 19 tests with degenerate options and inputs
""")
rep(F, r"""\texttt{check\_exact.py} 1.6 s. These add up to 608.6 s, about ten minutes of one machine.""",
r"""\texttt{check\_exact.py} 1.6 s. These add up to 608.6 s, about ten minutes of one machine. Verifier 2's own computation of 19 November, by the member \texttt{BUILD.txt} of its archive: a machine with 4 cores; the table 27 s, the search with the parameter 72 61 s.""")
rep(F, r"""has for level 4 the entry ``$6.8\cdot10^{9}$ nodes, 66 s''.""",
r"""has for level 4 the entry ``$6.8\cdot10^{9}$ nodes, 66 s''. By Verifier 2's report (Section 5.5) the exhaustive computation with its own programs took 27 seconds for the table and 61 seconds for the search on 4 cores, with 1.03 GB of memory for the tables of the search.""")
rep(F, r"""which the first command writes again. Nothing was streamed.
""",
r"""which the first command writes again. Nothing was streamed. Of Verifier 2's computation, by its report (Section 10): kept are the programs, every log, and for each run its root list, its list of values with counts and its best leaves; not kept is its table (763{,}597{,}288 bytes), which its table program makes again.
""")

# ------------------------------------------------------------------ list of sources
F = 'checks/paper_sources.txt'
s = get(F)
assert 'verification2/paper-stage4a-check.md' not in s
buf[F] = s.rstrip('\n') + '\nb685e6b58918d97303e13898526498cf295ed5667b4033ea4112c5a76ce1324f 31267 verification2/paper-stage4a-check.md\n8c3c0689f6c1bf11e18eb95998e76ab9a44e1e451544797e0ceb887ed6a01086 87188 verification2/paper-stage4a-check.zip\n'

for f, s in buf.items():
    open(P + f, 'w').write(s)
    print('written', f, len(s))
