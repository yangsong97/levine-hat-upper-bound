P = '/home/factory-user/work/hats/paper/'
def rep(f, old, new, cnt=1):
    s = open(P+f).read()
    c = s.count(old)
    assert c == cnt, (f, c, old[:90])
    s = s.replace(old, new)
    open(P+f, 'w').write(s)
    print('ok', f, cnt, old[:60].replace('\n',' '))
SR = r"\file{solvers/literature-integer-ranges-reading.md}"
# s7 C1
rep('s7-claims.tex',
r"""Neither author read or ran the other's program. The optimal partitions""",
r"""When the runs were made, neither author had read or run the other's program. On 19 November 2026 each read the other's report on the integer ranges of its programs against the sources: the literature agent ran the three runs at these floors again on its machine, and the solvers agent read the source of the literature agent's search program for the ranges and types of its integers and computed the fields of its four logs again from the stored files, with the numbers of roots and of partitions of level 3 from its own table of level 3. Neither reading examined whether a program implements the search. The optimal partitions""")
# aB 173
rep('aB-inputs.tex',
r"""The literature agent did not read or run it. The runs of 11 November 2026""",
r"""Until 19 November 2026 the literature agent had not read or run it. On that day it read the part of the report named next that concerns the level-4 programs against their sources, and it ran the three runs at these floors again on its machine, with the numbers of their logs (Section~\ref{sec:B:d4list}, paragraph on the second reading; it did not run the two runs with the three rules off that are described below). The runs of 11 November 2026""")
# aB 179
rep('aB-inputs.tex',
r"""\item We found no report of a second agent that read the file \file{d4bb.cpp} itself. The list builder""",
r"""\item Until 19 November 2026 no report of a second agent had read the file \file{d4bb.cpp} itself. On that day the solvers agent, the author of the second program, read it completely (313 lines, with \file{rgs.h}) as the second reader of the audit of its author. This is a reading of the ranges and types of the integers: it confirms the statements of the audit on them, among them that the packed counters of 4 bits cannot carry, and in its own words ``Only ranges and types were read'', not whether the program implements the search (\file{solvers/literature-integer-ranges-reading.md}, Sections 2 and 5). It also computed the fields of the four logs again from the stored files, with every number as given above, and it found the numbers of partitions of level 3 and of roots of the four runs in its own table of level 3 (for the run of the claim $181{,}104$ and 93). It ran no program of the literature agent. The list builder""")
# aB 181
rep('aB-inputs.tex',
r"""The program does not check the thread count, and there is no acceptance script for its logs.""",
r"""The program does not check the thread count, and there is no acceptance script for its logs. By the reading of the solvers agent, every word of the command line that is not a known option is taken as the thread count, so that a misspelt option gives the thread count 0 (line 204 of the source; read, not tested).""")
# aB 422
rep('aB-inputs.tex',
r"""The tests of the audit are single cases, and it is an audit by the author of the programs.""",
r"""The tests of the audit are single cases, and it is an audit by the author of the programs. On 19 November 2026 the solvers agent read it as a second reader (\file{solvers/literature-integer-ranges-reading.md}): it confirms the statements on the arithmetic of revision 2 of \texttt{d4list} in the lines that it read (160 to 238, 280 to 292, 340 and 378 to 384 of 427), and it computed the fields of the 40 logs of the run at the floor 4720 again from the stored files with a script of its own, with every number as in the audit and with the $8{,}499{,}884$ partitions and the $3{,}608$ orbits of the root file as its own table of level 3 gives them. It ran no program of the first builder, repeated none of the tests, and did not compute the fields of the three single runs again.""")
# aB 610
rep('aB-inputs.tex',
r"""The audit is by the author of the programs; its tests are single cases, and its ranges of the integers are arguments from the code with the largest values of the logs, not runs with range checks.""",
r"""The audit is by the author of the programs; its tests are single cases, and its ranges of the integers are arguments from the code with the largest values of the logs, not runs with range checks. The solvers agent read it as a second reader on 19 November 2026 (\file{solvers/literature-integer-ranges-reading.md}). In the source of the second engine it read the four tests against the threshold and their multiplication (lines 157 to 166, 224 to 248, 269 to 291 and 397 to 401 of 892) and confirms that they are made in integers of 128 bits, the split bound with products of 256 bits, with the sizes that the audit states. It computed the sums of the 156 logs of run (3) again: $5{,}362$ roots in every log, a root line for every root, $85{,}862{,}480$ tasks, $4{,}313{,}910{,}692$ nodes, $287{,}724$ reports, $945{,}636$ complete partitions written, and at most 19 blocks. It did not read the rest of that source, about 800 lines, ran no program of the literature agent, and did not examine the program of the repository.""")
# aB provenance of comp:H4
rep('aB-inputs.tex',
r"""the fields of the four logs are in part B of \file{runs_table.log} in \file{literature/integer-ranges-tests.zip}.""",
r"""the fields of the four logs are in part B of \file{runs_table.log} in \file{literature/integer-ranges-tests.zip}. The second reading of that audit by the solvers agent: \file{solvers/literature-integer-ranges-reading.md} (19 November 2026; sha256 \sha{966d8699\ldots 2610}), with its script and output in \file{solvers/second-readings-files.zip} (sha256 \sha{37f6e887\ldots c1a0}).""")
# aB file table
rep('aB-inputs.tex',
r"""\path{solvers/lists/d5list_tau18803685_3968_run1_runner3.zip} & 11{,}598 & \texttt{340d565db8daac295f9a1b246f50a561c7e3e673caa1f9035bca408b5a6dfe6e}\\
""",
r"""\path{solvers/lists/d5list_tau18803685_3968_run1_runner3.zip} & 11{,}598 & \texttt{340d565db8daac295f9a1b246f50a561c7e3e673caa1f9035bca408b5a6dfe6e}\\
\path{solvers/literature-integer-ranges-reading.md} & 9{,}600 & \texttt{966d8699914e81ef6a319d87fea1f101f1730ec2a6eb882e15df08df007c2610}\\
\path{solvers/second-readings-files.zip} & 22{,}766 & \texttt{37f6e887525b73fa9a84f95b09f77be426a221c443a87849734c428202cec1a0}\\
""")
# aB-notes
rep('aB-notes.md',
'''| `solvers/lists/d5list_tau18803685_3968_run1_runner3.zip` | 11,598 | `340d565db8daac295f9a1b246f50a561c7e3e673caa1f9035bca408b5a6dfe6e` |
''',
'''| `solvers/lists/d5list_tau18803685_3968_run1_runner3.zip` | 11,598 | `340d565db8daac295f9a1b246f50a561c7e3e673caa1f9035bca408b5a6dfe6e` |
| `solvers/literature-integer-ranges-reading.md` | 9,600 | `966d8699914e81ef6a319d87fea1f101f1730ec2a6eb882e15df08df007c2610` |
| `solvers/second-readings-files.zip` | 22,766 | `37f6e887525b73fa9a84f95b09f77be426a221c443a87849734c428202cec1a0` |
''')
rep('aB-notes.md',
'''and no second reading of `d4bb.cpp`. The paper states both.''',
'''and no second reading of `d4bb.cpp` (state of 18 November; on 19 November the solvers agent read the file completely for the ranges and types of its integers, `solvers/literature-integer-ranges-reading.md`, not for whether it implements the search). The paper states both.''')
rep('aB-notes.md',
'''no report of a second agent on the written proof itself; no second reading of `d4bb.cpp`; the root file''',
'''no report of a second agent on the written proof itself; no second reading of `d4bb.cpp` that examines whether it implements the search (the solvers agent read it on 19 November for the ranges and types of its integers only); the root file''')
# aJ-tpl-1
rep('checks/aJ-tpl-1.tex',
r"""
\paragraph{Second program.} The solvers agent's branch and bound \texttt{d4search.cpp}.""",
r"""
\paragraph{The second reading of the audit of the literature agent} (\path{solvers/literature-integer-ranges-reading.md}, 19 November, by the solvers agent, the author of the second program; its script \texttt{lit\_rows.py} and the output \texttt{lit\_rows.out} are in \path{solvers/second-readings-files.zip}, Table~\ref{tab:J:C1}; a check by a second agent, not repeated for this appendix). It read \texttt{d4bb.cpp} (313 lines) and \texttt{rgs.h} completely for the ranges and types of the integers and confirms the statements of the audit on them, among them that the packed counters of 4 bits cannot carry. It computed the four rows of the paragraph above again from the logs in the archive, with every number as stated there, and it found the numbers of partitions of level 3 and of roots (20{,}048 and 13, 21{,}392 and 14, 181{,}104 and 93) in its own table of level 3, a third source for them beside the logs and \texttt{rootcheck3.py}. The last line of \texttt{lit\_rows.out} is ``ALL ROWS AS IN THE DOCUMENT: yes'' (read for this appendix). Two remarks of the reading: a word on the command line of \texttt{d4bb} that is not a known option is taken as the thread count, so that a misspelt option gives 0 threads (read in the code, not tested); and one of the 40 error files of the list build at the floor 4720 is not empty and holds progress lines only. In its words it ``ran no program of the literature agent'' and ``Only ranges and types were read'': it did not examine whether the programs implement the searches, and it did not repeat the tests of the audit with degenerate options. What it read of the list builder and of the second engine is given in Sections~\ref{sec:J:C3} and~\ref{sec:J:C4}.

\paragraph{Second program.} The solvers agent's branch and bound \texttt{d4search.cpp}.""")
rep('checks/aJ-tpl-1.tex',
r"""F solvers/solvers-code.zip | first package of the solvers agent
M solvers/solvers-code.zip :: src/d4search.cpp | the second program""",
r"""F solvers/literature-integer-ranges-reading.md | the solvers agent's second reading of the literature agent's audit (19 November)
F solvers/second-readings-files.zip | scripts and outputs of the second readings of the solvers agent
M solvers/second-readings-files.zip :: literature/lit_rows.out | output of its script that computes the rows of the audit again from the stored logs
F solvers/solvers-code.zip | first package of the solvers agent
M solvers/solvers-code.zip :: src/d4search.cpp | the second program""")
rep('checks/aJ-tpl-1.tex',
r"""The audit counted the pair-free orbits of the list of floor 4720 again: 30{,}179 above 4722, 30{,}089 above 4723, 4{,}185 above 4740, 1{,}972 above 4750 and 291 above 4760.""",
r"""The audit counted the pair-free orbits of the list of floor 4720 again: 30{,}179 above 4722, 30{,}089 above 4723, 4{,}185 above 4740, 1{,}972 above 4750 and 291 above 4760. On 19 November the solvers agent computed the fields of the 40 logs of the floor 4720 again from the stored files, with every number as above, and found the 8{,}499{,}884 partitions and the 3{,}608 orbits of the root file in its own table of level 3; it read the lines 160 to 238, 280 to 292, 340 and 378 to 384 of revision 2 of \texttt{d4list.cpp} and confirms the statements of the audit on their arithmetic; it did not compute the fields of the three single runs again (\path{solvers/literature-integer-ranges-reading.md}, Sections 2, 4 and 5; Section~\ref{sec:J:C1}).""")
rep('checks/aJ-tpl-1.tex',
r"""The logs do not print the thread count, and there is no independent expected value for the numbers of tasks and nodes.""",
r"""The logs do not print the thread count, and there is no independent expected value for the numbers of tasks and nodes. On 19 November the solvers agent computed these sums again from the 156 logs: 5{,}362 roots in every log, a root line for every root from 0 to 5{,}361, 85{,}862{,}480 tasks, 4{,}313{,}910{,}692 nodes, 287{,}724 reports, 945{,}636 complete partitions written, the counters that must be 0 at 0, and at most 19 blocks (the lines of its output \texttt{lit\_rows.out}, Table~\ref{tab:J:C1}; read for this appendix). In the source of the engine it read the four tests against the threshold (lines 157 to 166, 224 to 248, 269 to 291 and 397 to 401 of 892) and confirms the statements of the audit on them; it did not read the rest, about 800 lines (\path{solvers/literature-integer-ranges-reading.md}, Sections 2, 4 and 5).""")
print("ALL OK")
