#!/usr/bin/env python3
# upd_main73.py : Verifier 2's check of stage 4a (verification2/paper-stage4a-check.md, b685e6b5...324f) worked into the held copy.
import re, sys, io
P = '/home/factory-user/work/hats/paper/'
V = '/tmp/v2s4a/paper-stage4a-check/'
buf = {}
def get(f):
    if f not in buf: buf[f] = open(P + f).read()
    return buf[f]
def rep(f, old, new, cnt=1):
    s = get(f)
    n = s.count(old)
    assert n == cnt, (f, n, cnt, old[:90])
    buf[f] = s.replace(old, new)
def repline(f, prefix, suffix, new):
    L = get(f).split('\n')
    hit = [i for i, l in enumerate(L) if l.startswith(prefix)]
    assert len(hit) == 1, (f, len(hit), prefix[:60])
    assert L[hit[0]].endswith(suffix), (f, L[hit[0]][-120:])
    L[hit[0]] = new
    buf[f] = '\n'.join(L)

# ---- facts of the logs that the new text cites (asserted here)
def has(fn, s):
    t = open(V + fn).read()
    assert s in t, (fn, s)
for fn in ('run_L40_own.log', 'run_L56_own.log', 'run_L72_own.log', 'run_L73_own.log', 'run_L72_file.log'):
    has(fn, 'root nodes discarded by (ii): 0')
has('run_L72_own.log', 'SEARCH: roots 93, root nodes discarded by (ii): 0; tasks (nodes kept after 3 outside labels): 19953; threads 4')
has('run_L72_own.log', 'children generated (placements tried) 6791056166 = discarded by (i) 9057802 + discarded by (ii) 5926748016 + kept 855250348')
has('run_L72_own.log', 'leaves (complete partitions not discarded) 16671664; largest number of blocks at a leaf 13; different values Nt among the leaves 242')
has('run_L72_own.log', 'violations of the hyperplane average): 0; leaves whose 15 N_n were recomputed from the definition on the 16 points: 17110, different from the table values: 0')
has('run_L72_own.log', 'largest Nt among the leaves 11475615744, on 832 leaves; its value h = 7 Nt / 2^24 = 4788/1; compared with 4860 - L = 4788: equal')
has('run_L72_own.log', 'RESULT: the search ended; by the proposition every partition of level 4 has h <= max(4860 - L, best leaf) = 4788')
has('run_L72_own.log', 'ROOTS (own): partitions with the root condition: 181104; orbits under G_3: 93; partitions in these orbits: 181104; images with another N: 0; lowest N of a root: 81920')
has('run_L72_own.log', 'TABLE: N >= 81920: 181104 partitions, largest entry below 81920: 81664;  N >= 80576: 8499884 partitions, largest entry below 80576: 80512')
has('run_L72_own.log', 'largest 82944 on 3920 partitions; smallest 57344')
has('roots_L139.log', 'ROOTS (own): partitions with the root condition: 8499884; orbits under G_3: 3608; partitions in these orbits: 8499884; images with another N: 0; lowest N of a root: 80576')
has('run_L73_own.log', 'SEARCH: roots 93, root nodes discarded by (ii): 0; tasks (nodes kept after 3 outside labels): 20012; threads 3')
has('run_L73_own.log', 'children generated (placements tried) 8292754224')
has('run_L73_own.log', 'leaves (complete partitions not discarded) 20959072; largest number of blocks at a leaf 13; different values Nt among the leaves 258')
has('run_L73_own.log', 'largest Nt among the leaves 11475615744, on 832 leaves')
has('run_L40_own.log', 'SEARCH: roots 13, root nodes discarded by (ii): 0; tasks (nodes kept after 3 outside labels): 2699; threads 4')
has('run_L40_own.log', 'children generated (placements tried) 17984631')
has('run_L40_own.log', 'leaves (complete partitions not discarded) 6728')
has('run_L56_own.log', 'SEARCH: roots 14, root nodes discarded by (ii): 0; tasks (nodes kept after 3 outside labels): 3285; threads 4')
has('run_L56_own.log', 'children generated (placements tried) 343525627')
has('run_L56_own.log', 'leaves (complete partitions not discarded) 530680')
has('compare_lit.log', 'RESULT: ALL EQUAL')
has('compare_lit.log', 'are the first 93 lines of data/d3_orbits_317plus.txt as a set of lines: True')
has('compare_lit.log', 'lines 1 to 93 have N >= 81920, lines 94 to 585 have N < 81920 (largest 81664)')
has('compare_lit.log', 'the same 832 lines as at L = 72')
has('orb4_L72.log', 'RESULT: 832 lines in 11 orbits under G_4; partitions in these orbits: 250880')
has('planted_L73.log', 'RESULT: the normalised partitions of the orbits are EXACTLY the lines of BESTFILE')
has('printed.log', 'ev: blocks 5; pair-free: True')
has('printed.log', 'omega_4 = 9/8')
has('l5_test.log', 'among the best leaves: 832 of 832')
has('d3own_today.log', 'partitions 190899322, unset 0, distinct values 77, min 57344, max 82944 (count 3920)')
has('d3own_today.log', 'byte-identical with the table of 12 November')
has('d3own_today.log', 'exit 0 after 27 s')
has('BUILD.txt', 'h4own d3own.bin 72 own 4 run_L72_own      (61 s)')
has('BUILD.txt', 'h4own d3own.bin 72 lit/data/d3_orbits_317plus.txt 4 run_L72_file   (65 s)')
has('BUILD.txt', 'h4own d3own.bin 73 own 3 run_L73_own      (about 95 s)')
has('BUILD.txt', 'h4own d3own.bin 40 own 4 run_L40_own      (6 s)')
has('BUILD.txt', 'h4own d3own.bin 56 own 4 run_L56_own      (8 s)')
has('BUILD.txt', 'd3own d3own_today.bin 4')
has('BUILD.txt', 'g++ (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0;  machine: Linux 6.1.189+ x86_64, 4 cores')
assert len([l for l in open(V + 'degenerate.log').read().strip().split('\n')[1:]]) == 19
R = open('/home/factory-user/.factory/spaces/[identifier of the folder]/docs/verification2/paper-stage4a-check.md').read()
for q in ['VERIFIED as a proof. No error and no gap.', 'VERIFIED by my own computation', 'Nobody but me has read these two programs.', 'I have not read or run any of them', 'the same argument in 12 lines', 'opened no file of another agent while writing it', 'what I bring is a second program with the same numbers', 'evidence for the program assumption of each of them. It is not a proof of\neither, and both authors are sessions of one model', '768 have 5 blocks and 64 have 6; all 832 are pair-free', '645,120 elements', 'No sub-agent task was used for any part of this report.', '1.03 GB', 'Written 02:14 UTC']:
    assert re.sub(r'\s+', ' ', q) in re.sub(r'\s+', ' ', R), q

A = 'aB-inputs.tex'
# E1
rep(A, r"""The result is a file that is byte-identical to the file \file{d3_scores.bin} of the literature agent's kit; 77 different values, the maximum on 3{,}920 partitions.""",
r"""The result is a file that is byte-identical to the file \file{d3_scores.bin} of the literature agent's kit; 77 different values, the maximum on 3{,}920 partitions. On 19 November 2026 Verifier 2 ran the program again, for its check of the first three sections of this appendix (Section~\ref{sec:B:H4}, item ``Who checked the written proof of the method''). The log of that run states $190{,}899{,}322$ partitions, ``unset 0'', 77 different values, the smallest 57344 and the largest 82944 with the count 3920, 27 seconds, and that the file is ``byte-identical with the table of 12 November'' (\file{d3own_today.log}, read for this appendix). In the same check it computed parts (b) and (c) of Computation~\ref{comp:B:d3} from this table with a new program of its own, \texttt{h4own}. By the report this program builds $G_3$ from its definition ($2{,}688$ different permutations of the 14 labels), takes each partition with $N\ge c$ that lies in no orbit found so far as a representative, and forms all its images. Its logs state every number of (b) and (c): the largest entry 82944 on 3920 partitions and the smallest 57344; $181{,}104$ partitions with $N\ge81920$ in 93 orbits, with ``images with another N: 0'', and the largest entry below 81920 equal to 81664 (\file{run_L72_own.log}); $8{,}499{,}884$ partitions with $N\ge80576$ in $3{,}608$ orbits, and the largest entry below 80576 equal to 80512 (\file{roots_L139.log}; both logs read for this appendix). Its verdict on Computation~\ref{comp:B:d3}, for (a) and for (b) and (c): ``VERIFIED by my own computation''. By its report no one but Verifier 2 has read these two programs.""")
# E2
rep(A, r"""The literature agent's orbit program \texttt{d3orbits} and its file of the 585 orbit representatives were not checked by a second agent of the project; the count of 93 orbits for 81920 is from this program and from the log of the search of Section~\ref{sec:B:H4}.""",
r"""Until 19 November 2026 the literature agent's orbit program \texttt{d3orbits} and its file of the 585 orbit representatives had not been checked by a second agent of the project, and the count of 93 orbits for 81920 was from this program and from the log of the search of Section~\ref{sec:B:H4}. Since that day both counts of (c) are computed by Verifier 2 from the group (item ``Verifier 2's table'' above). By its comparison its 93 representatives, each the smallest block string of its orbit with its value and the size of the orbit, are the first 93 lines of that file as a set of lines, and the lines 94 to 585 have $N<81920$, the largest 81664 (\file{compare_lit.log} of its archive, read for this appendix); by its report its $3{,}608$ representatives are the $3{,}608$ lines of the root file of the list builder. What stays not covered: no second agent has read or run the program \texttt{d3orbits} (Verifier 2, on the programs of the literature agent and on the second program of Section~\ref{sec:B:H4}: ``I have not read or run any of them''), and of the lines 94 to 585 of the file, which the run of Computation~\ref{comp:H4} does not use, the comparison states only that their values are below 81920.""")
# provenance of B.2
rep(A, r"""is not in the folder and is made again by the program in 22 seconds).""",
r"""is not in the folder and is made again by the program in 22 seconds, and in 27 seconds in the run of 19 November 2026).""")
rep(A, r"""\file{rootcheck3.py} and its two logs).""",
r"""\file{rootcheck3.py} and its two logs). Verifier 2's computation of 19 November 2026 of the table again, of parts (b) and (c) and of the orbits: \file{verification2/paper-stage4a-check.md} (sha256 \sha{b685e6b5\ldots 324f}), Section 3, with the logs \file{d3own_today.log}, \file{run_L72_own.log}, \file{roots_L139.log} and \file{compare_lit.log} in \file{verification2/paper-stage4a-check.zip} (sha256 \sha{8c3c0689\ldots 1086}).""")
# E3
rep(A, r"""For $L=72$ these are the orbits that Definition~\ref{def:B:A4} asks for.""",
r"""For $L=72$ these are the orbits that Definition~\ref{def:B:A4} asks for. Since 19 November 2026 the search $\cA_4(72)$ has also been run to its end by a second program, Verifier 2's \texttt{h4own}, on its own table and its own root list, with the same result (item ``A second run of the search'' below). So Computation~\ref{comp:H4} holds as well under the program assumption for that program alone, with Verifier 2's table and root list in the place of those of the literature agent.""")
# E4
rep(A, r"""the optimal partitions are 250,880, in 11 orbits)''. In detail:""",
r"""the optimal partitions are 250,880, in 11 orbits)''. The words of the board on the 832 leaves say more than the run at $L=72$ and Proposition~\ref{prop:B:A4} give. Rule (ii) has ``$\le$'', so a normalised partition with $h$ equal to $4860-L=4788$ may be discarded, and the proposition does not say that the leaves with the value 4788 represent all optimal partitions (a remark of Verifier 2 in its check of 19 November 2026). That the 832 leaves do represent them, and the count of $250{,}880$, rest on the lists (item ``The lists'' below) and, since that day, on a run of Verifier 2 at $L=73$ (item ``A second run of the search'' below). In detail:""")
# E5
rep(A, r"""No report of a second agent of the project is on this derivation itself: the literature agent states that it knows of ``no report of a second agent on Sections 2 and 3'' of its document ``themselves''. What exists is on the list builder of Section~\ref{sec:B:d4list}.""",
r"""Until 19 November 2026 no report of a second agent of the project was on this derivation itself: the literature agent stated that it knew of ``no report of a second agent on Sections 2 and 3'' of its document ``themselves''. What existed was on the list builder of Section~\ref{sec:B:d4list}.""")
rep(A, r"""The proof is written out in full in this appendix, so that it can be checked here. The orchestrator has recorded on 18 November 2026 that Verifier 2 is to check it in this paper ``as a first reading''.""",
r"""The proof is written out in full in this appendix, so that it can be checked here, and the orchestrator recorded on 18 November 2026 that Verifier 2 is to check it in this paper ``as a first reading''. \emph{That check exists since 19 November 2026} (\file{verification2/paper-stage4a-check.md}; written at 02:14 UTC by its head). It is on Sections~\ref{sec:B:prelim}, \ref{sec:B:d3} and~\ref{sec:B:H4} as they were given out ahead of the fourth stage of this paper. The lemmas, the definition, the proposition, the two computations and the proofs of these sections are character for character the text that it read; what has been changed since is in the paragraphs on evidence and in the provenance paragraphs, which now report the check. Its verdicts: Lemmas~\ref{lem:B:sorted}, \ref{lem:B:sym} and~\ref{lem:B:placed} ``VERIFIED as a proof''; Lemma~\ref{lem:B:avg} the same, given Lemma~\ref{lem:L5}, which it verified in its check of the first stage; Definition~\ref{def:B:A4}, Proposition~\ref{prop:B:A4} and its proof ``VERIFIED as a proof. No error and no gap.''; Computations~\ref{comp:B:d3} and~\ref{comp:H4} ``VERIFIED by my own computation''. In its words ``proven'' means that it derived the proof again, step by step, and no sub-agent task was used for any part of the report. It read the internal source only after its own derivation and found there ``the same argument in 12 lines''. Points of the proof that it examined closely: that the labels of a hyperplane $T_n$, $n\ne8$, are placed in the order of the indices of level 3, so that the prefix maximum in item (2) of Definition~\ref{def:B:A4} is defined at every node; that the root list may hold more than one representative of an orbit, or further partitions; that nothing in the proof uses pair-freeness; and what the proposition does not say (the remark on the 832 leaves above). What its verdict rests on, as it states it: the proposition; Lemmas~\ref{lem:A:restr}, \ref{lem:L5} and~\ref{lem:O} and the definitions of Section~\ref{sec:defs}, which it verified in its check of the first stage and read again; and the assumption that its two programs, the table program and the search program of the item ``A second run of the search'' below, do what their text says (``Nobody but me has read these two programs''). It discloses that on 12 November 2026 it had read the list builder \texttt{d4list} completely, a program that by its author's description is \texttt{d4bb} with additions, so that the design of these programs was known to it when it wrote its own; in its words it ``opened no file of another agent while writing it''.""")
# E6
rep(A, r"""and for the numbers of tasks, nodes and leaves the only values to compare with are those of the record of the repository.""",
r"""and for the numbers of tasks, nodes and leaves the only values to compare with were, until 19 November 2026, those of the record of the repository; since that day there are those of Verifier 2's program, which are the same at $L=40$, 56 and 72 (item ``A second run of the search'' below).""")
# E7 + E8
rep(A, r"""add up to the sum that the program used.
\item \emph{The second program.}""",
r"""add up to the sum that the program used. Verifier 2 evaluated the 832 best leaves of its own run with an evaluator of its own, which is other code than its search: $H_4=\frac{57}{160}$ on all of them, 768 with 5 blocks and 64 with 6, all pair-free (its report, Section 5.4); and the hyperplane average with the term $32\,\omega_4$ of Lemma~\ref{lem:B:avg} (a) holds with equality on all of them (\file{l5_test.log}: ``among the best leaves: 832 of 832''). For the partition printed in Computation~\ref{comp:H4} its log states 5 blocks, pair-free, $H_4=\frac{57}{160}$ by that evaluator and by the definition in plain Python with fractions, twelve numbers $N_n$ equal to 82944 and three equal to 79872, and $\omega_4=\frac98$ (\file{printed.log}; both logs read for this appendix).
\item \emph{A second run of the search, by a second agent with its own program.} For its check of 19 November 2026 Verifier 2 wrote a program \texttt{h4own} (219 lines) from Definition~\ref{def:B:A4} as it is printed here, and ran the search $\cA_4(72)$ to its end on its own table and its own root list, with 4 threads, in 61 seconds. The log of this run (\file{run_L72_own.log}, read for this appendix) states: ``roots 93, root nodes discarded by (ii): 0''; $19{,}953$ tasks; ``children generated (placements tried) 6791056166'', of which $9{,}057{,}802$ were discarded by rule (i), $5{,}926{,}748{,}016$ by rule (ii) and $855{,}250{,}348$ kept; $16{,}671{,}664$ leaves with 242 different values of $\Nt$; the largest $\Nt$ among the leaves $11{,}475{,}615{,}744$, on 832 leaves, ``compared with 4860 - L = 4788: equal''; no leaf against the hyperplane average; $17{,}110$ leaves whose 15 numbers $N_n$ were computed again from the definition, without table and without transport, none different from the table; and the last line ``RESULT: the search ended; by the proposition every partition of level 4 has h <= max(4860 - L, best leaf) = 4788''. A run with the first 93 lines of the literature agent's root file in the place of its own list has the same numbers (\file{run_L72_file.log}). Its runs at $L=40$ and 56 have 13 and 14 roots, $17{,}984{,}631$ and $343{,}525{,}627$ children generated and $6{,}728$ and $530{,}680$ leaves. Its script \file{compare_lit.py} reads the stored logs and data of \texttt{d4bb} as data. By the log of that script the two programs agree at $L=40$, 56 and 72 in every field that both print: the partitions of level 3 with the root condition, the roots, the tasks, the nodes, the leaves, the number of different values, the best leaf, and every value with its count that the logs of \texttt{d4bb} print; at $L=72$ all 242 values with their counts are equal and the 832 best leaves are the same lines; the last line is ``RESULT: ALL EQUAL'' (\file{compare_lit.log}, read for this appendix). \emph{A run at $L=73$,} where $4860-L=4787$ is below the maximum: 93 roots, $8{,}292{,}754{,}224$ children generated, $20{,}959{,}072$ leaves, and the largest $\Nt$ again $11{,}475{,}615{,}744$ on 832 leaves, the same 832 lines as at $L=72$ (\file{run_L73_own.log}, \file{compare_lit.log}). The proof of Proposition~\ref{prop:B:A4} shows more than the proposition states: every case in which the normalised partition $P'$ is not a leaf ends with $h(P)\le4860-L$, so a partition with $h>4860-L$ is equivalent under $G_4$ to a leaf. Hence these 832 leaves represent all optimal partitions. Under $G_4$, which the report builds from its definition ($645{,}120$ elements), they lie in 11 orbits with $250{,}880$ partitions, all pair-free (\file{orb4_L72.log}: ``RESULT: 832 lines in 11 orbits under G\_4; partitions in these orbits: 250880''); and by a test that uses no code of the search, the partitions of these 11 orbits that have a root of the list on the root labels and no hyperplane above the root hyperplane are exactly the 832 leaves (\file{planted_L73.log}). \emph{The limits, as the report states them.} No one but Verifier 2 has read \texttt{h4own} or its table program. The agreement with \texttt{d4bb} is, in its words, ``evidence for the program assumption of each of them. It is not a proof of either, and both authors are sessions of one model''. The test of completeness covers the orbits of the optimal partitions only; for the rest of the search tree the evidence is the agreement of the counts with \texttt{d4bb} at three values of $L$. Verifier 2 did not read or run \texttt{d4bb}, the table and orbit programs of the literature agent or the second program \texttt{d4search}. By its tests the program refuses 18 degenerate inputs with a non-zero exit status and without a result line (thread counts that are 0, negative or not a number; values of $L$ that are out of range or not a number; too few arguments; an empty, short or missing table; a root file that is cut, empty or missing, lacks a root, has a root twice, or has a wrong orbit size or a wrong value), and at $L=0$, where there is no root, it ends with the true line that every partition has $h\le4860$ (\file{degenerate.log}, 19 cases).
\item \emph{The second program.}""")
# E9
rep(A, r"""\item A report of a second agent of the project on the written proof itself (first item above).""",
r"""\item A reading by another agent of the two programs of Verifier 2 behind its check of 19 November 2026 (\texttt{d3own} and \texttt{h4own}): by its report no one but their author has read them. Until that day this item was the report of a second agent on the written proof itself; that report exists now (first item above).""")
# E10
rep(A, r"""a further optional bound that the list runs do not use, and a self-check.""",
r"""a further optional bound that the list runs do not use, and a self-check. Verifier 2's check of 19 November 2026 did not read \texttt{d4bb.cpp} either; in its words, ``what I bring is a second program with the same numbers''.""")
# E11
repline(A, r"""\item The root file of the run at $L=72$ (93 of the 585 lines of the file of orbit representatives) was made and checked by the literature agent's programs only.""",
        r"""a root file with one value lowered was accepted and gave a smaller search.""",
r"""\item Until 19 November 2026 the root file of the run at $L=72$ (93 of the 585 lines of the file of orbit representatives) had been made and checked by the literature agent's programs only. The program compares the number of partitions in the orbits of its roots with the table ($181{,}104$ on both sides). The earlier reports of Verifier 2 on a root file are on the file of the list builder with 3{,}608 lines, which is another file. The new computation of the file of 18 November 2026 (Section~\ref{sec:B:d3}) is by the author of the programs. It matters for this reason: by a test of the same audit, \texttt{d4bb} uses the value and the orbit size on each line of the root file without a check, and its test of completeness counts with these sizes; a root file with one value lowered was accepted and gave a smaller search. Since 19 November 2026 these 93 lines are covered by a second agent: Verifier 2 computed the 93 orbits from the group, found its 93 representatives with their values and orbit sizes to be the 93 lines as a set of lines, and ran its own search on its own list and on these 93 lines, with the same numbers (Section~\ref{sec:B:d3}, item ``Not covered''; item ``A second run of the search'' above). So the 93 lines hold exactly one representative of every orbit that Definition~\ref{def:B:A4} asks for at $L=72$. Still not covered by a second agent: the other 492 lines of the file, which the run of Computation~\ref{comp:H4} does not use.""")
# E12
rep(A, r"""Both programs ran on machines of one type.""",
r"""Both programs ran on machines of one type. By the build file of its archive (\file{BUILD.txt}), Verifier 2's runs of 19 November 2026 were made with \texttt{g++} 13.3.0 on a machine with Linux on x86-64 and 4 cores; no report says that this is a machine of another type.""")
# E13
rep(A, r"""This paper takes no verification of the two inputs from that audit; the reports on them are cited in this appendix directly.""",
r"""This paper takes no verification of the two inputs from that audit; the reports on them are cited in this appendix directly. The check of Verifier 2 of 19 November 2026 (first item of the evidence above) is another report; it is on this appendix, it verifies Computation~\ref{comp:H4}, and it says nothing on Computation~\ref{comp:H5}.""")
# E14
rep(A, r"""a sub-agent of the author of the paper; no further agent has verified it. It is kept apart from the evidence above.""",
r"""a sub-agent of the author of the paper; no further agent has verified it, except that what item (1) says has since been computed by Verifier 2 with a program of its own, without use of the reader's count (Section~\ref{sec:B:d3}, items ``Verifier 2's table'' and ``Not covered''). It is kept apart from the evidence above.""")
# E15a
rep(A, r"""Section 7 (cell 24) and Section 12 (point 1). The test of rule (ii) at the root node:""",
r"""Section 7 (cell 24) and Section 12 (point 1). The check of the written proof and the second run of the search by a second agent: \file{verification2/paper-stage4a-check.md} (Verifier 2, 19 November 2026, 02:14 UTC by its head; sha256 \sha{b685e6b5\ldots 324f}; 31{,}267 bytes), Section 0 (the verdicts), Section 1 (what it read; the disclosure), Sections 2 to 4 (the lemmas, the table and the orbits, the proposition), Section 5 (its program, its runs, the comparison with the stored logs of \texttt{d4bb}, the tests), Section 6 (the run at $L=73$ and the orbits under $G_4$), Section 8 (its four remarks) and Section 9 (what it relied on and what it did not check); its programs, scripts, logs, root lists, value lists and best leaves are in \file{verification2/paper-stage4a-check.zip} (sha256 \sha{8c3c0689\ldots 1086}; 87{,}188 bytes; 45 members; the 44 sha256 values of its member \file{SHA256.txt} were computed again for this appendix and are equal), of which \file{BUILD.txt} and the logs named in the text were read for this appendix. The text that the check read is lines 30 to 194 of the source file of this appendix in \file{paper/stage4a-appendixB.zip} (sha256 \sha{ba6267f6\ldots dbd6}), a file with the sha256 \sha{3482c5e3\ldots 7562}; that the numbered statements and the proofs of these lines are unchanged was computed for this paper with the script \file{checks/stmt_diff.py} of the source archive. The test of rule (ii) at the root node:""")
# E15b
rep(A, r"""and the rules are stated for a node, the root node included, where the source says ``a child''.""",
r"""and the rules are stated for a node, the root node included, where the source says ``a child''; in the four runs of Verifier 2, at $L=40$, 56, 72 and 73, no root node is discarded by rule (ii) (the field ``root nodes discarded by (ii): 0'' of their logs), so that at these values the two readings give the same search.""")
# E16 file table
rep(A, r"""\path{verification2/overview-audit-note-v3-add.zip} & 17{,}318 & \texttt{b2c2e297b84f5aa63583b5ab2a16642703bcb1a5b8999c673040f4f3afb2ed58}\\
""",
r"""\path{verification2/overview-audit-note-v3-add.zip} & 17{,}318 & \texttt{b2c2e297b84f5aa63583b5ab2a16642703bcb1a5b8999c673040f4f3afb2ed58}\\
\path{verification2/paper-stage4a-check.md} & 31{,}267 & \texttt{b685e6b58918d97303e13898526498cf295ed5667b4033ea4112c5a76ce1324f}\\
\path{verification2/paper-stage4a-check.zip} & 87{,}188 & \texttt{8c3c0689f6c1bf11e18eb95998e76ab9a44e1e451544797e0ceb887ed6a01086}\\
""")

for f, s in buf.items():
    open(P + f, 'w').write(s)
    print('written', f, len(s))
