#!/usr/bin/env python3
# upd_main82d.py : held round after stage 5, part d: Appendix J templates, paper_sources.txt, fill_status.py, two sentences of s7
import re, sys
P = '/home/factory-user/work/hats/paper/'
buf = {}
def get(f):
    if f not in buf: buf[f] = open(P + f).read()
    return buf[f]
def rep(f, old, new, cnt=1):
    s = get(f); n = s.count(old)
    assert n == cnt, (f, n, cnt, old[:90])
    buf[f] = s.replace(old, new)

# ---- s7: two sentences made exact
F = 's7-claims.tex'
rep(F, r"""By the same audit every other producer behind this claim gives the published file byte for byte when it is run again, and for three class runs no terminal output was stored (run again by the author, with the published class files as the result).""",
r"""By the same audit every producer behind this claim and behind Claim~\ref{C:O3} was run again and gives the published file byte for byte, with three exceptions that depend on the threads: these four lists (the same as sets), two columns of examples in the table of the 1{,}940 pairs of Claim~\ref{C:O3} (the table itself is identical), and the witness that a test program prints for a partition of kind F (its answers are identical). One list of cases of 354 MB is not in the folder; its log lines and the class file made from it equal the published ones. For three class runs no terminal output was stored (run again by the author, with the published class files as the result).""")
rep(F, r"""ran the designs agent's checker of record again on every stored file of this claim, with a binary that has the sha256 of the binary of the run, and found the same lines; it also repeated both runs of the program that closes the 384 and the 128 nodes on its own.""",
r"""ran the designs agent's checker of record again on every stored file of this claim and found the same lines, and it repeated both runs of the program that closes the 384 and the 128 nodes on its own (the output for the 128 nodes byte for byte, and all 384 lines of the nodes of the other). By its report the binaries that it built from the published sources have the sha256 values that the records and the designs agent's reading of the fourth stage name.""")

# ---- Appendix J, part 0: who has read the appendix
F = 'checks/aJ-tpl-0.tex'
rep(F, r"""(the appendix as it stood in the fourth stage of this paper; reports of 19 November). Three reports compare the appendix with the folder and with the files of their authors. None of them is a check of a program.""",
r"""(the appendix as it stood in the fourth stage of this paper and, for the last report named here, in the fifth; reports of 19 November). Three reports on the fourth stage compare the appendix with the folder and with the files of their authors. None of them is a check of a program.""")
rep(F, r"""The present state of the appendix answers the six points and the ten items.""",
r"""The present state of the appendix answers the six points and the ten items. Verifier 2, in its short check of the fifth stage (\path{verification2/paper-stage5-check.md}, Section 3), computed the tables of that stage again: ``164 rows of files, 14 rows of groups and 470 rows of archive members, 648 in all'', all equal; of the table of the internal documents ``141 of 141''; and of the manifest ``769 of 769 files equal the folder, 240,915,574 bytes''. It read the parts of the appendix that speak of its own reports or of the structure agent's reading of Appendix~\ref{app:B}, and it did not hold the new sentences on programs, runs and readings of other agents against their reports.""")

# ---- Appendix J, part 3: the member rows of the structure agent's archive
F = 'checks/aJ-tpl-3.tex'
rep(F, r"""F structure/tree-checkers-reading.zip | structure agent: programs and logs of \path{structure/tree-checkers-reading.md}
""",
r"""F structure/tree-checkers-reading.zip | structure agent: programs and logs of \path{structure/tree-checkers-reading.md}, both parts (the archive of its version 2)
M structure/tree-checkers-reading.zip :: tree-checkers-reading/part2/refwalk.py | second part: its reference program for the statement that a root is closed
M structure/tree-checkers-reading.zip :: tree-checkers-reading/part2/logs_roots_static.txt | second part: the roots of the two lists of the build compared
M structure/tree-checkers-reading.zip :: tree-checkers-reading/part2/logs_tests_p2d.txt | second part: the weight line that ends after the direction
M structure/tree-checkers-reading.zip :: tree-checkers-reading/part2/logs_tests_p2f.txt | second part: the printed largest leaf bound near the limit of the range
""")
s = get(F)
i = s.index('%%TABLE C9 |'); j = s.index('\n%%END', i)
ins = r"""
H The audits of the structure agent and of Verifier 2 of their own programs (19 November 2026), and the second reading of the second
F structure/integer-ranges.md | structure agent: audit of its own programs behind Claims~\ref{C:recK} to~\ref{C:lists} and behind the expected sets (integer ranges, floating point, degenerate inputs, the stored field of every run); an audit by the author, with no second reader when this appendix was generated
F structure/integer-ranges.zip | its tests and logs, and two programs that were in no archive before
F verification2/integer-ranges.md | Verifier 2: audit of its own programs behind Claims~\ref{C:d4} to~\ref{C:ladder}; an audit by the author
F verification2/integer-ranges.zip | its tests and logs
F designs/verifier2-integer-ranges-reading.md | designs agent: second reading of the audit of Verifier 2
F designs/tests/verifier2-integer-ranges-reading.zip | its scripts and logs"""
buf[F] = s[:j] + ins + s[j:]

# ---- Appendix J, part 4
F = 'checks/aJ-tpl-4.tex'
rep(F, r"""F designs/tests/integer-ranges.zip | its tests and logs
""",
r"""F designs/tests/integer-ranges.zip | its tests and logs
F literature/designs-integer-ranges-reading.md | literature agent, 19 November: second reading of that audit, outside the two files of \texttt{typeB}
F literature/designs-integer-ranges-reading-tests.zip | its tests and logs
""")
rep(F, r"""later on that day the structure agent read \texttt{treechk6} completely and the certificate check of \texttt{treecheck2p} (\path{structure/tree-checkers-reading.md}).""",
r"""later on that day the structure agent read \texttt{treechk6} completely and the certificate check of \texttt{treecheck2p} (\path{structure/tree-checkers-reading.md}). On 19 November it read every line of \texttt{treecheck2p}, and the parts of \texttt{treechk6} for the rules (R) and (S) and for the walk, against the written rules (version 2 of that report; the last item of the next paragraph).""")
rep(F, r"""which it confirms step by step with one remark (Appendix~\ref{app:G}) and without a comparison of the functions for the rules (R) and (S) with their theorems;""",
r"""which it confirms step by step with one remark (Appendix~\ref{app:G}) and, in that version, without a comparison of the functions for the rules (R) and (S) with their theorems;""")
rep(F, r"""on the second pass of the designs agent over the 1{,}306 streams (the item before the last).""",
r"""on the second pass of the designs agent over the 1{,}306 streams (the item on the scan by the designs agent, above). In the folder since 19 November, 04:10 UTC by its head: version 2 of \path{structure/tree-checkers-reading.md}, with the second part of the reading (the next item).
\item \emph{The two checkers against the written rules} (\path{structure/tree-checkers-reading.md}, version 2, Section 9; a reading by a second agent, with tests; by its own statement its lemmas and its Proposition T have no second reader, and nobody else has read the reference program of its tests). The structure agent read every line of \texttt{treecheck2p.cpp} (166 lines) and, of \texttt{treechk6.cpp}, the lines of the rules (R) and (S) and of the walk. Its result is that both implement the written rules; Appendix~\ref{app:G}, items (L4) and (L5), and Section~\ref{sec:status:single}, item~\ref{it:W}, give the content, with the three defects of \texttt{treecheck2p} that it names. Fields of three logs in the directory \texttt{part2} of its archive (Table~\ref{tab:J:Wdef}), read for this appendix. \texttt{logs\_roots\_static.txt}: ``node of the list line as treecheck2p reads it = root string of ladder.tsv (which is in the renamed form): 1306 of 1306'', ``root string and threshold of ladder.tsv = a line of roots1306.txt: 1306 of 1306'' and ``largest number of blocks of a root: 10''. \texttt{logs\_tests\_p2d.txt}, on a weight line that ends after the direction: for the text in which the line of direction 16 is replaced by \texttt{w 16}, ``treecheck2p ACCEPTS (largest leaf bound printed: 13660/3); treechk6 rejects; reference False (bound of the weights that the reference reads: 13720/3)''; for the text without that line all three reject. \texttt{logs\_tests\_p2f.txt}, on the printed largest leaf bound: with $2^kW=66{,}979{,}249{,}315{,}256{,}896$ at every leaf (``0.9150 of the limit'') and the threshold $\frac{12680}3$ the line has ``treecheck2p ACCEPTS, exit 0'' and the printed ``largest leaf bound 12640/3'', and it counts 5 products of line 25 of the source that reach $2^{127}$; with $2^kW=2^{55}$ and with $2^kW=16$ the program prints $\frac{12680}3$, and the count is 0. These logs are outputs of programs of the structure agent on its machine; no acceptance script reads them. By the report no run of the build is affected: the driver \texttt{run\_part.py} requires the line \texttt{roots:} (the paragraph ``Checkers'' above), and the streams have the strict form of the generator by the scans of the items above.""")
s = get(F)
i = s.index('%%TABLE C12 |'); j = s.index('\n%%END', i)
# nothing added to Table C12

# ---- paper_sources.txt
F = 'checks/paper_sources.txt'
s = get(F)
add = ['verification2/paper-stage5-check.md', 'verification2/paper-stage5-check.zip', 'structure/integer-ranges.md', 'verification2/integer-ranges.md',
       'designs/verifier2-integer-ranges-reading.md', 'literature/designs-integer-ranges-reading.md']
for a in add:
    assert a not in s, a
if not s.endswith('\n'): s += '\n'
s += ''.join('0' * 64 + ' 0 ' + a + '\n' for a in add)
buf[F] = s

# ---- fill_status.py: the quotations
F = 'checks/fill_status.py'
rep(F, r""" "(d) the reading of the checkers rule by rule (structure agent) and a second agent's reading of the corollaries for `treechk2` to `treechk5`",
""",
r""" "(d) the reading of the checkers rule by rule: DONE by the structure agent on 2026-11-19",
 "STILL OPEN under (d): a second agent's reading of the corollaries for `treechk2` to `treechk5`, and a second reader for Proposition T and Lemma 5",
 "not checked by the orchestrator",
 "three defects of `treecheck2p`",
 "only (a) is new",
 "each by the author's side, with no run found affected",
 "published on 19 November, 03:15 and 03:22 UTC",
 "each saying that no stored run is affected",
 'this row said "not yet published" until then',
""")

for f, s in buf.items():
    open(P + f, 'w').write(s)
print('ok', {f: len(s) for f, s in buf.items()})
