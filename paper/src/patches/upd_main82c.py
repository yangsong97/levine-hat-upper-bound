#!/usr/bin/env python3
# upd_main82c.py : held round after stage 5, part c: s7-claims.tex, aB-inputs.tex, aC-search.tex, s9 (one sentence)
import re, sys
P = '/home/factory-user/work/hats/paper/'
S='/home/factory-user/.factory/spaces/[identifier of the folder]/docs/'
buf = {}
def get(f):
    if f not in buf: buf[f] = open(P + f).read()
    return buf[f]
def rep(f, old, new, cnt=1):
    s = get(f); n = s.count(old)
    assert n == cnt, (f, n, cnt, old[:90])
    buf[f] = s.replace(old, new)

# ---------------- s7
F = 's7-claims.tex'
# C1
rep(F, r"""\emph{Not covered:} a reading of the search programs of Verifier 2 and of the structure agent by another agent, and a reading of the literature agent's search program as an implementation of the search by a second agent""",
r"""\emph{Not covered:} a reading of the search programs of Verifier 2 and of the structure agent by another agent; an audit of the integer ranges and of degenerate inputs of these two programs (the audits of the two agents of their own programs, both of 19 November 2026, do not cover them; for Verifier 2's program this is a remark of the designs agent, the second reader of its audit); and a reading of the literature agent's search program as an implementation of the search by a second agent""")
# C9
rep(F, r"""The case lists of Theorems~\ref{thm:E} and~\ref{thm:F} with a second pattern of the kinds $\Qbar$, E, F and their classes were computed by two agents only (the structure agent and Verifier 2).""",
r"""The case lists of Theorems~\ref{thm:E} and~\ref{thm:F} with a second pattern of the kinds $\Qbar$, E, F and their classes were computed by two agents only (the structure agent and Verifier 2). By the audit of the structure agent of its own programs (19 November 2026; an audit by the author, with no second reader when this version was closed), its program writes the four case lists of Theorem~\ref{thm:F} with two members of kind F in an order that depends on the thread schedule of the run, so that the choice of the class representatives of these four lists depends on the run that made the list; the set of cases is the same in every run, the published lists, class files and nodes are consistent with each other, and any representative of a class serves. By the same audit every other producer behind this claim gives the published file byte for byte when it is run again, and for three class runs no terminal output was stored (run again by the author, with the published class files as the result). Verifier 2's own enumerations of the case lists were read line by line by the designs agent, as second reader of Verifier 2's audit of its programs, for ranges, types and self-checks, and run with a build that stops at an overflow: no finding; it did not check that the enumeration is the one of the theorems.""")
# C10
rep(F, r"""The records of the two checkers of Verifier 2 for the certificates at 4725 hold no byte count and no sha256 of the files that were read; the files are members of two archives of the shared folder.""",
r"""The records of the two checkers of Verifier 2 for the certificates at 4725 hold no byte count and no sha256 of the files that were read; the files are members of two archives of the shared folder. The first checker of Verifier 2 does not test the threshold of its command line (found on 19 November 2026 by the designs agent, the second reader of Verifier 2's audit of its programs; the audit states it for the second checker); its stored log for the tree of class (ii) has the line \texttt{tau = 4725/1}, and its driver for the 128 files passes the fixed threshold 4725. On the same day the literature agent, the second reader of the designs agent's audit, ran the designs agent's checker of record again on every stored file of this claim, with a binary that has the sha256 of the binary of the run, and found the same lines; it also repeated both runs of the program that closes the 384 and the 128 nodes on its own.""")
# C11
rep(F, r"""Of the checkers of this claim, an agent other than the author has read only the certificate arithmetic of the reductions agent's checker in C++ and the differences between its three states (Section~\ref{sec:status}, item~\ref{it:checkers}).""",
r"""On 19 November 2026 the literature agent, the second reader of that audit, ran the designs agent's checkers of record again on every stored file of this claim (the same lines) and wrote 31 of the 70 streams without a stored line of the checker again: 31 of 31 have the byte count and the sha256 of the tables. Of the checkers of this claim, an agent other than the author has read against the rules only the certificate arithmetic of the reductions agent's checker in C++, and the differences between its three states (Section~\ref{sec:status}, item~\ref{it:checkers}). For the second readings of two audits the designs agent has read the source of Verifier 2's second checker completely, and the literature agent the places of the designs agent's checkers that the findings of its audit name; these are readings for limits, thresholds and degenerate inputs.""")
# C12
rep(F, r"""\textbf{Open when this stage was closed:} the second part of the structure agent's reading of the two checkers (against the written rules, rule by rule). The source of neither checker had been read""",
r"""\textbf{Done since the fifth stage:} the second part of the structure agent's reading of the two checkers, against the written rules, rule by rule (19 November 2026). By it both checkers implement the rules as they are written. For Verifier 2's checker it confirms Proposition W for all five rules. For the designs agent's checker it proves a statement of its own (Proposition T of its report): on a text of a form that it calls regular, which includes $2^kW\le2^{55}$ at every entry with a scale, with one file and the line for the roots in the output, an exit status 0 implies an accepted tree for the node of the list. It names three defects of that checker outside this form, none with a false bound and none met in a run of the build by its account (Section~\ref{sec:status:single}, item~\ref{it:W}; Appendix~\ref{app:G}, item (L5)). \textbf{Open when this version was closed:} a second reader for that proposition, and for the lemma of the same report by which no closure of Verifier 2's checker rests on itself. The source of neither checker had been read""")

# ---------------- aB
F = 'aB-inputs.tex'
rep(F, r"""and its 832 best leaves are, line for line, the 832 lines of the file of 11 November.""",
r"""and its 832 best leaves are the 832 lines of the file of 11 November, as sets of value, number of blocks and block string. (The fifth stage of this paper said ``line for line''; the lines of the two files differ in their form, as Verifier 2 remarks.) Verifier 2 has since made this comparison itself, with a program of its own on the stored files of the solvers agent (its check of the fifth stage, Section 4): the 832 lines of the file of 11 November, every one with the value of the maximum, 768 with 5 blocks and 64 with 6, are equal as such sets to the best leaves of four of its runs, and the logs of the rerun of the second and third state have the numbers of roots and of leaves of its four logs.""")
rep(F, r"""(a comparison by the author of this program, on the stored files of Verifier 2).""",
r"""(a comparison by the author of this program, on the stored files of Verifier 2; and, since its check of the fifth stage of this paper, a comparison by Verifier 2 itself, on the stored files of the author of this program, with the same result).""")
rep(F, r"""Its finding on this appendix, two rows of that table that were behind the folder, is answered in Section~\ref{sec:B:files}.""",
r"""Its finding on this appendix, two rows of that table that were behind the folder, is answered in Section~\ref{sec:B:files}. In its short check of the fifth stage (\file{verification2/paper-stage5-check.md}, 19 November 2026) Verifier 2 derived again the six steps (W1) to (W6) of the paragraph that follows the proof of Proposition~\ref{prop:B:A4}, each ``right''; it found all 74 rows of the table of files of this appendix equal to the folder or to the members of the archives (and it corrects its count of the fourth stage: of the ten rows that it had not checked then, nine are members of archives and one is a file of the folder whose path is printed in two parts); and it found that the mark [GAP 2] and the paragraphs on the two readings of Section~\ref{sec:B:H4} say what the two reports say. It did not check the eight states of the source of the second program, the record of the session or the reruns of the states.""")
rep(F, r"""\path{verification2/paper-stage4-check.md} & 29{,}202 & \texttt{3748d20419b95d7c964f50f2790feff109b41a3b56374f43d9a0ee46e1d23810}\\""",
r"""\path{verification2/paper-stage4-check.md} & 29{,}202 & \texttt{3748d20419b95d7c964f50f2790feff109b41a3b56374f43d9a0ee46e1d23810}\\
\path{verification2/paper-stage5-check.md} & 20{,}729 & \texttt{0bed7018f48e1228c471e2a4e5809028ac659be36a62b8050ae7974372925926}\\""")

# ---------------- aC
F = 'aC-search.tex'
ov = open(S+'reductions/proof-overview.md').read()
q = "reaches nodes with 2 or 3 free vectors, while the real runs enter direct mode with 8"
print('overview has the quotation:', q in ov)
if q not in ov:
    k = ov.find('while the real runs enter direct mode with 8'); print(repr(ov[k-120:k+60]))
rep(F, r"""Verifier 2's test ``reaches nodes with 2 or 3 free vectors; the real runs enter direct mode with 8'' (words of the overview of the project, which the note of Verifier 2 on that overview found right)""",
r"""Verifier 2's test ``reaches nodes with 2 or 3 free vectors, while the real runs enter direct mode with 8'' (words of the overview of the project, which the note of Verifier 2 on that overview found right; the fifth stage of this paper had a semicolon in the place of ``, while'')""")
rep(F, r"""Its finding on this appendix, three quotations in the table of the evidence, is answered in the rows of G9 and G13 of that table.""",
r"""Its finding on this appendix, three quotations in the table of the evidence, is answered in the rows of G9 and G13 of that table. Its short check of the fifth stage (\file{verification2/paper-stage5-check.md}, 19 November 2026) finds the three quotations answered rightly, with the remark that one of them was right in content and not word for word, which is corrected in this version; it finds 50 of the 52 rows of the table of sources equal to the folder, the other two naming earlier versions of a document as such; and of the one sentence on the program that the fifth stage changed in Step 1 of Section~\ref{sec:C:alg} it says: ``I did not compare it with the program.'' That sentence is the statement of the author of the program, and no proof uses it.""")
rep(F, r"""\path{verification2/paper-stage4-check.md} (19 November 2026)&29{,}202&\texttt{3748d20419b95d7c964f50f2790feff1\allowbreak 09b41a3b56374f43d9a0ee46e1d23810}\\""",
r"""\path{verification2/paper-stage4-check.md} (19 November 2026)&29{,}202&\texttt{3748d20419b95d7c964f50f2790feff1\allowbreak 09b41a3b56374f43d9a0ee46e1d23810}\\
\path{verification2/paper-stage5-check.md} (19 November 2026)&20{,}729&\texttt{0bed7018f48e1228c471e2a4e5809028\allowbreak ac659be36a62b8050ae7974372925926}\\""")

# ---------------- s9: the sentence on the structure agent's own search
F = 's9-status.tex'
rep(F, r"""(The same holds for the structure agent's own search behind that claim: its audit lists the archive with that program among those that it did not cover.)""",
r"""(The structure agent's own search for that maximum, which Claim~\ref{C:H4} names beside Verifier 2's, is not covered by its audit either: the audit lists the archive with that program among those that it does not cover.)""")

for f, s in buf.items():
    open(P + f, 'w').write(s)
print('ok', {f: len(s) for f, s in buf.items()})
