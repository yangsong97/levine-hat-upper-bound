#!/usr/bin/env python3
# upd_main76.py : Verifier 2's check of the rest of stage 4 (verification2/paper-stage4-check.md, 3748d204...3810):
# findings 2 to 6 of its Section 8 and the verdicts of its Section 4, worked into the held copy.  Finding 1 (Section 11) is not touched.
import re
P = '/home/factory-user/work/hats/paper/'
S = '/home/factory-user/.factory/spaces/[identifier of the folder]/docs/'
buf = {}
def get(f):
    if f not in buf: buf[f] = open(P + f).read()
    return buf[f]
def rep(f, old, new, cnt=1):
    s = get(f); n = s.count(old)
    assert n == cnt, (f, n, cnt, old[:90])
    buf[f] = s.replace(old, new)
R = re.sub(r'\s+', ' ', open(S + 'verification2/paper-stage4-check.md').read())
for q in ['No error and no gap in a statement or a proof of stage 4.', 'VERIFIED as proofs', 'I had no earlier report on these',
          'read; consistent with their use; Definition C.list is weaker than Definition B.complete, as both places say',
          'right where they are mathematics; sentences on programs of other agents not checked',
          'the remark is right: no proof needs the property of the heuristic', 'VERIFIED as a proof; first reading by a second agent',
          'read as a definition; **not compared with the program**', 'the table of the Computations is complete; Claim 13 computed',
          'the consequences follow from Corollary C.cert (b), (c), given the Assumption and Computation d4list; the numbers of the records agree with `recorded-sets-check.md`; the other numbers of the runs not checked',
          'the programs of other agents were not run for this report', 'which is complete', 'Written 02:55 UTC',
          'read as the definition of the algorithm; every arithmetic statement in it computed again',
          'The integer `FloorCap` occurs in exactly the twelve lines that the paper names',
          'I hold the unpacked directory, not the archive 0307e2ce itself; that the directory came from that archive rests on the record of my session',
          'agrees in every row but one']:
    assert q in R, q
V4 = r'\file{verification2/paper-stage4-check.md}'

# ================================================================== Section 9
F = 's9-status.tex'
rep(F, r"""The rest of Appendix~\ref{app:B}, Appendices~\ref{app:C} and~\ref{app:J} and Sections~\ref{sec:claims} to~\ref{sec:outlook} have not been checked by Verifier 2.""",
r"""Verifier 2 has checked the rest of the fourth stage as well (\file{verification2/paper-stage4-check.md}, 19 November 2026, written at 02:55 UTC by its head, sha256 \sha{3748d204\ldots 3810}; it read the source files of the stage). Its verdict: ``No error and no gap in a statement or a proof of stage 4.'' The rest of Appendix~\ref{app:B} (the lemma on cuts, the kernel lemma, the oscillation lemma, the two list builders, the search of the repository, Proposition~\ref{prop:B:Eprime}) is ``VERIFIED as proofs'', each statement derived again; so are Sections~\ref{sec:C:setting}, \ref{sec:C:bounds} and~\ref{sec:C:proof} of Appendix~\ref{app:C}, every lemma, theorem, corollary and proposition, among them Lemma~\ref{lem:C:H6caps}, which no second agent had read before. The algorithm of Section~\ref{sec:C:alg} was read as a definition, with its arithmetic computed again; it was not compared with the program, except where earlier reports of Verifier 2 had read the code. Assumption~\ref{ass:C:program} is not verified: it is an assumption. Parts (a) and (c) of Computation~\ref{comp:d4list} and the partition printed in Computation~\ref{comp:MAX} were computed again by it. In Section~\ref{sec:claims}, part (a) of every claim names a statement that is verified as a proof, the table of the Computations is complete, and Claim~\ref{C:arith} was computed. In the table of Section~\ref{sec:chain} the claims are right in every row but one, which is corrected in this version. All 580 rows of the tables of files of Appendix~\ref{app:J} agree with the folder or with the members of the archives. The limits, as the report states them: the programs of other agents were not run for it; the sentences on reports, tests and measurements of other agents were not held against those reports; Steps 1 to 10 of the algorithm were not compared with the source; Section~\ref{sec:credit} was not checked, apart from the finding on the document behind it; and the PDF was not compared with the source beyond its first page. It has six findings, none on a statement or a proof: the document behind Section~\ref{sec:credit} has a newer version in the folder; one sentence of Section~\ref{sec:status:reader} kept a wording that an earlier finding had objected to; one cell of the table of Section~\ref{sec:chain} was wrong, and the diagram there was incomplete; rows of tables of files were behind the folder; three quotations of Appendix~\ref{app:C} were words of another document than the one named; and sentences that the two checks of this stage overtake. The second to the sixth are worked into this version; the first is not.""")
rep(F, r"""and its report was not in the project's folder at the time named in the head of the table.""",
r"""and its report was not in the project's folder at the time named in the head of the table. Since the check of stage 4 no row has this state.""")
rep(F, r"""of which one part has a report, the first three sections of Appendix~\ref{app:B} (since 19 November 2026, 02:14 UTC by the head of the report), and the rest had none.""",
r"""whose two reports exist since 19 November 2026: one on the first three sections of Appendix~\ref{app:B} (02:14 UTC by its head) and one on the rest (02:55 UTC by its head).""")
rep(F, r"""the structure agent's separate reading of the same three sections, \file{structure/paper-appendixB-H4-reading.md} (\sha{4882c1fe\ldots 576e});""",
r"""the structure agent's separate reading of the same three sections, \file{structure/paper-appendixB-H4-reading.md} (\sha{4882c1fe\ldots 576e}); Verifier 2's check of the rest of stage 4, \file{verification2/paper-stage4-check.md} (\sha{3748d204\ldots 3810});""")
rep(F, r"""no agent but their authors has read the programs of the two readings, and neither read or ran the programs of the literature agent or of the solvers agent.
""",
r"""no agent but their authors has read the programs of the two readings, and neither read or ran the programs of the literature agent or of the solvers agent. Verifier 2's check of the rest of stage 4 read the source files of stage 4 (the archive with the sha256 \sha{721303b4\ldots a1ed}). By a comparison made for this paper no numbered statement and no proof of any file has been changed since that stage; the changes are in paragraphs on evidence, in provenance paragraphs, in tables and in Sections~\ref{sec:claims} to~\ref{sec:status}, and they answer its findings or report the checks and readings that came after the stage. Where a row says ``Verified'' with this report, its limits apply: the programs of other agents were not run for it; the sentences on reports, tests and measurements of other agents were not held against those reports; and Assumption~\ref{ass:C:program} is not verified.
""")
# finding 2
rep(F, r"""and for the last of them its author has written a proof that none of its integers can overflow.""",
r"""and for the last of them its author has written a proof that, for every stream in which no number of a weight line has more than 18 digits, no overflow of an integer can change a result (one value can overflow, in the reading of a number of 19 or more digits, and it is discarded; item~\ref{it:W} of Section~\ref{sec:status:single}).""")

# rows of the table of 9.6
def setrow(rid, third=None, second=None):
    L = get(F).split('\n')
    hit = [i for i, l in enumerate(L) if re.match(r'^%%ROW %s ::' % re.escape(rid), l)]
    assert len(hit) == 1, (rid, len(hit))
    i = hit[0] + 1
    cells = L[i].split('&')
    assert len(cells) == 3, (rid, len(cells))
    if second: 
        old, new = second
        assert cells[1].count(old) == 1, (rid, old[:50]); cells[1] = cells[1].replace(old, new)
    if third is not None:
        if callable(third): cells[2] = third(cells[2])
        else: cells[2] = third
        assert cells[2].endswith(r'\\'), rid
    L[i] = '&'.join(cells)
    buf[F] = '\n'.join(L)
setrow('B2b', r"""\emph{Verified:} """ + V4 + r""" (Sections 1 and 4: both lemmas derived again, ``VERIFIED as proofs'').\\""")
setrow('B3', r"""\emph{Verified,} as far as this can be said of a definition: """ + V4 + r""" (Section 4: ``read; consistent with their use; Definition C.list is weaker than Definition B.complete, as both places say'').\\""")
setrow('B4', r"""\emph{Verified:} """ + V4 + r""" (Sections 1 and 4: the proof printed here derived again). For the statement in its source: \file{verification2/d4list-source-check.md}, Section 2.5.\\""",
       second=(r"""No report has read the proof that is printed here.""", r"""No report had read the proof that is printed here before the check of stage 4."""))
setrow('B5', r"""\emph{Verified:} """ + V4 + r""" (Section 1: the definition and Proposition~\ref{prop:B:d4list}, which uses it, derived again; Section 4: ``read; consistent with their use'').\\""")
setrow('B6', r"""\emph{Verified:} """ + V4 + r""" (Sections 1 and 4: Lemma~\ref{lem:B:phi}, the bounds of the rules R5 to R7, the normal form and the proposition derived again; ``I had no earlier report on these'').\\""")
setrow('B7', r"""\emph{Verified:} """ + V4 + r""" (Section 4: ``read; consistent with their use''; Section 1: the remark rests on Proposition~\ref{prop:C:LM} and Remark~\ref{rem:C:variants}, which the report verifies).\\""")
setrow('B8', r"""\emph{Verified,} for the statements and proofs as printed: """ + V4 + r""" (Sections 1 and 4: the inequality (A), the two lemmas and the proposition derived again). On the audit itself, the internal source, no report of a second agent exists.\\""")
setrow('B9', r"""\emph{Verified:} """ + V4 + r""" (Sections 1 and 4: derived again).\\""")
setrow('B11', r"""\emph{Verified,} with a limit: """ + V4 + r""" (Section 4: ``right where they are mathematics; sentences on programs of other agents not checked'').\\""")
setrow('C1', r"""\emph{Verified:} """ + V4 + r""" (Section 4; it notes that this definition is weaker than Definition~\ref{def:B:complete}, ``as both places say'').\\""")
for rid in ('C2', 'C5', 'C9', 'C10', 'C11'):
    setrow(rid, r"""\emph{Verified:} """ + V4 + r""" (Sections 2 and 4: derived again, ``VERIFIED as proofs'').\\""")
setrow('C6', lambda c: c.replace(r"""\emph{Ordered, not there:} Verifier 2's check of stage 4.""", r"""\emph{Verified:} """ + V4 + r""" (Sections 2 and 4: derived again)."""))
setrow('C8', lambda c: c.replace(r"""\emph{Ordered, not there:} Verifier 2's check of stage 4.""", r"""\emph{Verified:} """ + V4 + r""" (Sections 2 and 4: the proposition and the points (1) to (6) of the remark derived again)."""))
setrow('C13', r"""\emph{Verified,} with limits, for the text of the appendix: """ + V4 + r""" (Section 4: ``the consequences follow from Corollary C.cert (b), (c), given the Assumption and Computation d4list; the numbers of the records agree with recorded-sets-check.md; the other numbers of the runs not checked'').\\""")
setrow('C3', r"""\emph{Read by the author of the program only,} for the assumption: \file{solvers/integer-ranges.md}, Section 9.2. The solvers agent finds the clause ``true, with this reading'': the node is the stored array with its block numbers, and the threshold contains the oscillation bound that the node carries. Verifier 2's check of stage 4 (""" + V4 + r""", Section 4): ``the remark is right: no proof needs the property of the heuristic''; the assumption is, in its words, ``not verified and cannot be by a proof''.\\""")
setrow('C4', r"""\emph{Verified:} """ + V4 + r""" (Sections 2 and 4: Lemma~\ref{lem:C:G2grp} (a) to (d) and Lemma~\ref{lem:C:G2} derived again; the proof marked [GAP 3] is, in its words, complete). Read by the author of the program: \file{solvers/appendixC-reading.md}. Parts (a) to (c) are the facts that the program relies on, ``and in this form''; Step 2 agrees with the program.\\""")
setrow('C7', r"""\emph{Verified:} """ + V4 + r""" (Sections 2 and 4: ``VERIFIED as a proof; first reading by a second agent''). Read by the author of the program: \file{solvers/integer-ranges.md}, Section 9.3. The solvers agent, who is the author of the lemma, on the lemma as printed: ``noted; nothing to add''.\\""")
setrow('C12', r"""\emph{Read by the author of the program only,} for the comparison with the program: \file{solvers/appendixC-reading.md} (the steps against the source of version 7.3, in an earlier state of the appendix; its findings are worked in). Verifier 2's check of stage 4 (""" + V4 + r""", Sections 0 and 4): ``read as a definition; not compared with the program'', with every arithmetic statement of the steps computed again.\\""")
setrow('M4', r"""\emph{Verified:} """ + V4 + r""" (Sections 3 and 4: part (a) of every claim names a statement that is verified as a proof; ``the table of the Computations is complete; Claim 13 computed'').\\""")
setrow('M5', r"""\emph{Verified,} with one cell found wrong, which is corrected in this version: """ + V4 + r""" (Section 3 and finding 3: the column of the claims ``agrees in every row but one'', the row of Proposition~\ref{prop:TT}; the two smaller points of the finding, on statements that rows did not name and on the diagram, are worked in as well).\\""",
       second=(r"""the diagram shows Claim~\ref{C:H4} at one of its places only and Claim~\ref{C:d4} nowhere.""", r"""the diagram showed Claim~\ref{C:H4} at one of its places only and Claim~\ref{C:d4} nowhere (it is completed in this version)."""))
# rows that named the reading of the author first and the verifying report second: the verifying report first
def swap(c):
    m = re.match(r'^\\emph\{Read by the author of the program only:\} (.*?) \\emph\{Verified:\} (.*)\\\\$', c, re.S)
    assert m, c[:80]
    a, b = m.group(1).strip(), m.group(2).strip()
    assert a.endswith('.') and b.endswith('.'), (a[-20:], b[-20:])
    return r'\emph{Verified:} ' + b + ' Read by the author of the program: ' + a + r'\\'
for rid in ('G1', 'G3', 'G4', 'G8'):
    setrow(rid, swap)

# ================================================================== Section 8: table and diagram (finding 3)
F = 's8-chain.tex'
rep(F, r"""Lemmas~\ref{lem:H:two}, \ref{lem:I}, Corollary~\ref{cor:O3}, Theorem~\ref{thm:inherit}, Proposition~\ref{prop:TT},""",
       r"""Lemmas~\ref{lem:H:two}, \ref{lem:I}, \ref{lem:O}, Corollary~\ref{cor:O3}, Theorem~\ref{thm:inherit}, Proposition~\ref{prop:TT},""")
rep(F, r"""Theorem~\ref{thm:W}, Lemmas~\ref{lem:N}, \ref{lem:NB}&none\\""", r"""Theorem~\ref{thm:W}, Lemmas~\ref{lem:N}, \ref{lem:NB}&\ref{C:lists}, \ref{C:R34}\\""")
rep(F, r"""Theorems~\ref{thm:W2}, \ref{thm:UV}, \ref{thm:PP}, \ref{thm:D}, \ref{thm:E}&none\\""", r"""Theorems~\ref{thm:W2}, \ref{thm:UV}, \ref{thm:PP}, \ref{thm:D}, \ref{thm:E}, Lemma~\ref{lem:O}&none\\""")
rep(F, r"""Lemma~\ref{lem:TB} and the rules of the search&""", r"""Lemmas~\ref{lem:TB}, \ref{lem:I}, Proposition~\ref{prop:C:LM} and the rules of the search&""")
rep(F, r"""run J and its record (C7); trees at 4725 (C11); $\MAXfive$ (C4); pair theorems (C9, C10); Corollary O3 (C8)&""",
       r"""run J and its record (C7); trees at 4725 (C11); $\MAXfive$ (C4); pair theorems (C9, C10); Corollary O3 (C8); $\max H_4$ (C1), through Theorem W2 and the rules (R) and (P) of the trees; the lists of level 4 (C3), an input of C4 and C7&""")
rep(F, r"""run K and its record (C5, C6); the 1{,}306 trees (C12); $\MAXfive$ (C4); pair theorems (C9, C10); Corollary O3 (C8)&""",
       r"""run K and its record (C5, C6); the 1{,}306 trees (C12); $\MAXfive$ (C4); pair theorems (C9, C10); Corollary O3 (C8); $\max H_4$ (C1), through the rules (R) and (P) of the trees; the lists of level 4 (C3), an input of C4 and C5&""")

# ================================================================== Appendix C (findings 5 and 6)
F = 'aC-search.tex'
rep(F, r"""Hashes are in Section~\ref{sec:C:sources}. Words in quotation marks are theirs.""",
       r"""Hashes are in Section~\ref{sec:C:sources}. Words in quotation marks are theirs, with two exceptions that the rows of G9 and G13 name.""")
rep(F, r"""(version 4, line by line, ``including its exact re-check of the final weight system in integers, on which the validity of a prune rests'')""",
       r"""(version 4, line by line, ``including its exact re-check of the final weight system in integers (the conditions (P1) to (P3) and the sums $B$), on which the validity of a prune rests'', in the words of its note \file{verification2/overview-g13-precisions.md})""")
rep(F, r"""Not covered by Verifier 2: the heuristic (validity does not rest on it); ``the use of G9 outside direct mode''.\\""",
       r"""Not covered by Verifier 2: the heuristic (validity does not rest on it); ``the use of G9 outside direct mode'' (words of the overview of the project, \file{reductions/proof-overview.md}, which the note of Verifier 2 on that overview found right).\\""")
rep(F, r"""Verifier 2's test ``reaches nodes with 2 or 3 free vectors; the real runs enter direct mode with 8''; it compares counts, not sets;""",
       r"""Verifier 2's test ``reaches nodes with 2 or 3 free vectors; the real runs enter direct mode with 8'' (words of the overview of the project, which the note of Verifier 2 on that overview found right); it compares counts, not sets;""")
rep(F, r"""& Not re-derived by Verifier 2. Leaf-level tests below roots of level 4788 only;""",
       r"""& Not re-derived by Verifier 2 before 19 November 2026; derived again in its check of the fourth stage of this paper, as Lemma~\ref{lem:C:G2grp} (d). Leaf-level tests below roots of level 4788 only;""")
rep(F, r"""The proof has not yet been read by a second agent.""",
       r"""The proof had not been read by a second agent before 19 November 2026; on that day Verifier 2 verified it as a proof, in its check of the fourth stage of this paper (``first reading by a second agent'').""")
rep(F, r"""
\subsection{What is proven, what is assumed, what is evidence}\label{sec:C:three}
""",
r"""
\paragraph{The check of this appendix by a second agent.} Verifier 2 has checked this appendix in its check of the fourth stage of this paper (\file{verification2/paper-stage4-check.md}, 19 November 2026, Sections 0, 2, 4 and 7; hashes in Section~\ref{sec:C:sources}). Sections~\ref{sec:C:setting}, \ref{sec:C:bounds} and~\ref{sec:C:proof} are ``VERIFIED as proofs'': in its words every lemma, theorem, corollary and proposition was derived again, with every formula, and its Section 2 lists them. Among them are Lemma~\ref{lem:C:H6caps}, which no second agent had read before, and Lemma~\ref{lem:C:G2grp} with its part (d), the rule G12, which Verifier 2 had not derived before; the proof marked [GAP 3] is, in its words, complete. Section~\ref{sec:C:alg}, the algorithm, was ``read as the definition of the algorithm; every arithmetic statement in it computed again'', and it was not compared with the program, except where earlier reports of Verifier 2 had read the code: the rule G13 and the function \texttt{penBound} in version 4, the six functions of the split bound in version 5, rule (TB) in version 7, and the lines with \texttt{FloorCap} in version 7.3. By a search of the source of version 7.3 it found the integer \texttt{FloorCap} in exactly the twelve lines that this appendix names. In Sections~\ref{sec:C:evidence} to~\ref{sec:C:sources} every sentence about a report of Verifier 2 was held against that report and is right in content, and the numbers quoted were computed again. \emph{Not verified by it:} Assumption~\ref{ass:C:program} on the program, which is an assumption; the sentences about reports, tests and measurements of other agents, which were not held against those reports; and the numbers that the author of the engine, the structure agent and the literature agent measured, which it did not count. Its finding on this appendix, three quotations in the table of the evidence, is answered in the rows of G9 and G13 of that table.

\subsection{What is proven, what is assumed, what is evidence}\label{sec:C:three}
""")

# ================================================================== Appendix B: the check paragraph and the table of files (finding 4 (a))
F = 'aB-inputs.tex'
rep(F, r"""
\subsection{Notation and four lemmas}\label{sec:B:prelim}
""",
r"""
\paragraph{The check of this appendix by a second agent.} Verifier 2 has checked this appendix in two reports of 19 November 2026. The first, \file{verification2/paper-stage4a-check.md}, is on Sections~\ref{sec:B:prelim} to~\ref{sec:B:H4}; Section~\ref{sec:B:H4} reports it, together with a separate reading of the same sections by the structure agent. The second, \file{verification2/paper-stage4-check.md} (Sections 0, 1, 4 and 7), is on the rest. Its verdict for the rest is ``VERIFIED as proofs'', each statement derived again: Lemma~\ref{lem:B:cut}; Lemma~\ref{lem:B:kernel}; Lemma~\ref{lem:B:osc} with Lemma~\ref{lem:B:omnode}; Definition~\ref{def:B:A4list} and Proposition~\ref{prop:B:d4list}; for the second builder Lemma~\ref{lem:B:phi}, Lemma~\ref{lem:B:Rbounds}, Lemma~\ref{lem:B:R2p} and Proposition~\ref{prop:B:d4search} (``I had no earlier report on these''); the paragraph ``No passage to all completions''; for the search of the repository the inequality (A), Lemmas~\ref{lem:B:Ycaps} and~\ref{lem:B:Ysym} and Proposition~\ref{prop:B:Y}; and Proposition~\ref{prop:B:Eprime}. Remark~\ref{rem:B:engine} rests on Proposition~\ref{prop:C:LM} and Remark~\ref{rem:C:variants}, which the same report verifies. Computed by it on the file of the 30{,}179 lines: every value from the definition with its own evaluator, that every line is pair-free, that the size of an orbit times the order of its stabiliser is 645{,}120, the counts 291, 1{,}972, 4{,}185, 30{,}089, 30{,}090 and 30{,}179, the 11 lines at 4788 with 250{,}880 partitions, the hashes of the cuts, and that no value lies between 4721.9375 and 4722.375. Computed by it for the partition printed in Computation~\ref{comp:MAX}: 6 blocks, pair-free, $\unit H_5=\frac{147105}{31}$, $\omega_5=\frac{17}8$ and $K_5=\frac{2351283}{496}$. The sentences of Sections~\ref{sec:B:d4list} to~\ref{sec:B:MAX} that quote its reports are, by the report, right. \emph{Not covered by it:} the runs of the builders and of the searches (part (b) of Computation~\ref{comp:d4list}, Computations~\ref{comp:H5} and~\ref{comp:MAX}), because ``the programs of other agents were not run for this report''; the sentences about reports, tests and measurements of other agents; and the members of archives in ten rows of the table of files. Its finding on this appendix, two rows of that table that were behind the folder, is answered in Section~\ref{sec:B:files}.

\subsection{Notation and four lemmas}\label{sec:B:prelim}
""")
rep(F, r"""as they were in the folder of the project on 18 November 2026; all values were computed for this appendix with \texttt{sha256sum}.""",
       r"""as they are in the folder of the project on 19 November 2026; all values were computed for this appendix with \texttt{sha256sum}. The table was first made on 18 November 2026. By a finding of Verifier 2 in its check of the fourth stage, two of its rows were then behind the folder; for this version every row with a file of the folder was compared with the folder again, and the rows of documents that have a newer version name that version.""")
rep(F, r"""\path{literature/credit-and-review.md} (version 4) & 47{,}219 & \texttt{19c0dcef89bb7b645920450c028f11e1baf5dac88727a69d2deb9f39b09a6b1e}\\""",
       r"""\path{literature/credit-and-review.md} (version 6) & 65{,}223 & \texttt{b76678362cd2e4f21d8d503364b73abbcef7735ce6a09f3143f63937f8e105c0}\\""")
rep(F, r"""\path{literature/integer-ranges.md} & 49{,}260 & \texttt{7357852e375ab2ee7bc1d2a46bfa57022a6c0d6ae9013aed91b09f287a6829b1}\\""",
       r"""\path{literature/integer-ranges.md} (version 2) & 56{,}781 & \texttt{e9f434f0fdc199037f276c544efe86ed6ff3f4ce46c6917d056c66e48961f6c6}\\""")
rep(F, r"""\file{literature/credit-and-review.md} (sha256 \sha{2003ac2b\ldots ef66}), Section 4.1.""",
       r"""\file{literature/credit-and-review.md}, Section 4.1 (read in version 1, sha256 \sha{2003ac2b\ldots ef66}; the folder holds version 6, sha256 \sha{b7667836\ldots 05c0}, and by the lists of changes in its head its Section 4 is unchanged since version 1; the sentences quoted here were looked up again in version 6).""")
rep(F, r"""\file{literature/credit-and-review.md} (version 1, sha256 \sha{2003ac2b\ldots ef66}), Section 4.2.""",
       r"""\file{literature/credit-and-review.md}, Section 4.2 (read in version 1, sha256 \sha{2003ac2b\ldots ef66}; the folder holds version 6, sha256 \sha{b7667836\ldots 05c0}, whose Section 4 is by its head unchanged since version 1).""")
rep(F, r"""\file{literature/integer-ranges.md} (sha256 \sha{7357852e\ldots29b1}), Sections 2.1, 2.2, 3 (finding F9) and 5.1,""",
       r"""\file{literature/integer-ranges.md}, Sections 2.1, 2.2, 3 (finding F9) and 5.1 (read in version 1, sha256 \sha{7357852e\ldots29b1}; the folder holds version 2 of 19 November 2026, sha256 \sha{e9f434f0\ldots f6c6}, whose Sections 1 to 7 are by its head the text of version 1 and whose Section 8 is new),""")

# ================================================================== Appendix F2, [GAP 3]
F = 'aF2-pairs-EF.tex'
rep(F, r"""So the mark is narrowed and not closed: why the two archives differ is known, by the statement of their author, and nobody has compared the log in the two archives.""",
       r"""Verifier 2 has since compared the log in the two (its check of the fourth stage of this paper, \file{verification2/paper-stage4-check.md}, Section 6): the member \file{logs_step4.txt} of the archive of the folder (sha256 \sha{fffeaf23\ldots 701a}, 266 members) has 2{,}885 bytes and the sha256 \sha{8cfdd106\ldots 6bd1}, and the file of the same name in the directory that Verifier 2 unpacked on 13 November 2026 from the archive of that day (sha256 \sha{0307e2ce\ldots cbe1}, 146 files) has the same sha256. The limit that it states: it holds the unpacked directory and not that archive itself, and that the directory came from that archive rests on the record of its session. So the mark is closed up to this limit: the log that the note read is, by this comparison, the log of the archive in the folder.""")

for f, s in buf.items():
    open(P + f, 'w').write(s)
    print('written', f, len(s))
