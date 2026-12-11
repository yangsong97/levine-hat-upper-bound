#!/usr/bin/env python3
# upd_main80.py : the literature agent's audit, version 2 (literature/integer-ranges.md, e9f434f0...f6c6), Section 8:
# remark 1 is now tested; the level-3 tables; the 328 logs that the second reading did not read.
import re, hashlib, os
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
def sha(p): return hashlib.sha256(open(S + p, 'rb').read()).hexdigest()
def size(p): return '{:,}'.format(os.path.getsize(S + p)).replace(',', '{,}')
assert sha('literature/integer-ranges.md') == 'e9f434f0fdc199037f276c544efe86ed6ff3f4ce46c6917d056c66e48961f6c6'
assert sha('literature/integer-ranges-tests-2.zip') == '789a34aaf6dc0e3601a20cb5291a57f6653791b4a15973b499ecd8a9e8061571'
A = re.sub(r'\s+', ' ', open(S + 'literature/integer-ranges.md').read())
for q in ['equals my `d3_scores.bin` (`374f617f3049…`) minus 57,344 in all 190,899,322 entries',
          '**Behind them stand two scripts of mine and nothing else**: `runs_table.py` (version 1) and `logs484.py`', 'No second agent has read these logs.',
          'The tests of remark 1 are single cases at $L=40$.', 'Sections 1 to 7 are the text of version 1, unchanged',
          '216 runs at level 5 (among them the two logs of the check of C2', 'The check of C4 rests on the 156 logs that were read.']:
    assert q in A, q
t = open('/tmp/litir2/integer-ranges-tests-2/v2_tests.log').read()
for q in ['R1|reference|$ d4bb SCORES ROOTS 40 4|exit=0|tasks: 2699 (depth 3), threads 4, kernel symmetry off|nodes (placements tried): 17984631|complete partitions: 6728|',
          'R1|misspelt option after the thread count|$ d4bb SCORES ROOTS 40 4 -kernal|exit=0|tasks: 2699 (depth 3), threads 0, kernel symmetry off|nodes (placements tried): 3310|complete partitions: 0|RESULT: max H4 <= max(T_L, best leaf) = T_L|',
          'R1|misspelt option before the thread count|$ d4bb SCORES ROOTS 40 -kernal 4|exit=0|tasks: 2699 (depth 3), threads 4, kernel symmetry off|nodes (placements tried): 17984631|complete partitions: 6728|']:
    assert q in t, q

F = 'checks/aJ-tpl-1.tex'
rep(F, r"""so that a misspelt option gives 0 threads (read in the code, not tested); and one of the 40 error files""",
r"""so that a misspelt option gives 0 threads (read in the code by the reader; tested since by the author of the program for version 2 of its audit, \path{literature/integer-ranges.md}, Section 8, with the log \texttt{v2\_tests.log} of \path{literature/integer-ranges-tests-2.zip}, Table~\ref{tab:J:C1}, read for this appendix: at the parameter 40, where the reference run has ``threads 4'', 17{,}984{,}631 nodes and 6{,}728 complete partitions, the call with the word \texttt{-kernal} after the thread count ends with \texttt{exit=0}, ``threads 0'', 3{,}310 nodes, 0 complete partitions and the result line; with that word before the thread count the run has the numbers of the reference and ``kernel symmetry off'', so that the misspelt word is lost without a message; these are single cases at one parameter, and the four logs of the paragraph above print ``threads 4''); and one of the 40 error files""")
rep(F, r"""No acceptance script reads these two logs, and the logs of \texttt{hsearch} do not print the thread count.""",
r"""No acceptance script reads these two logs, and the logs of \texttt{hsearch} do not print the thread count. By version 2 of the audit (its Section 8) the two logs are among the 328 of the 484 logs of this engine that the second reader of the audit did not read: ``Behind them stand two scripts of mine and nothing else'', and ``No second agent has read these logs''; the 156 logs behind Claim~\ref{C:MAX} were read by that reader (Section~\ref{sec:J:C4}).""")
rep(F, r"""and the table of the values equals its own table of level 3 of 11 November in all 190{,}899{,}322 values (\path{literature/solvers-integer-ranges-level4-reading.md}, Section 1; a check by a second agent, not repeated for this appendix).""",
r"""and the table of the values equals its own table of level 3 of 11 November in all 190{,}899{,}322 values (\path{literature/solvers-integer-ranges-level4-reading.md}, Section 1; a check by a second agent, not repeated for this appendix; in the words of version 2 of its audit, Section 8, the file of the solvers agent equals its own ``minus 57,344 in all 190,899,322 entries'', the two programs storing the values with different offsets).""")
rep(F, r"""M literature/integer-ranges-tests.zip :: runs_table.log | its log
""",
r"""M literature/integer-ranges-tests.zip :: runs_table.log | its log
F literature/integer-ranges-tests-2.zip | scripts and logs that version 2 of that audit adds (19 November)
M literature/integer-ranges-tests-2.zip :: v2_tests.log | \texttt{d4bb} with a misspelt option; the cover words; the error files of the list build at 4720
M literature/integer-ranges-tests-2.zip :: logs484.out | the fields of all 484 logs of the engine \texttt{hsearch}, read again
""")

F = 'aB-inputs.tex'
rep(F, r"""so that a misspelt option gives the thread count 0 (line 204 of the source; read, not tested).""",
r"""so that a misspelt option gives the thread count 0 (line 204 of the source; read by that reader, and tested since by the author of the program for version 2 of its audit, Section 8: at $L=40$ a misspelt option after the thread count gives the exit status 0, ``threads 0'' and the result line after $3{,}310$ nodes, without a search; before the thread count it is lost without a message, and the run is complete, without the kernel rule; the four stored logs of the program print ``threads 4'').""")
old = r"""\path{literature/integer-ranges-tests.zip} & 44{,}413 & \texttt{7a6ea9cdcb929ef86fe833dd2278500d9397550ebe260b3c3a57a1eb9c21d9b6}\\
"""
rep(F, old, old + r'\path{literature/integer-ranges-tests-2.zip} & %s & \texttt{%s}\\' % (size('literature/integer-ranges-tests-2.zip'), sha('literature/integer-ranges-tests-2.zip')) + '\n')

F = 'checks/paper_sources.txt'
s = get(F)
p = 'literature/integer-ranges-tests-2.zip'
assert p not in s
buf[F] = s + '0' * 64 + ' 0 ' + p + '\n'
for f, s in buf.items(): open(P + f, 'w').write(s)
print('upd80 written:', ', '.join(sorted(buf)))
