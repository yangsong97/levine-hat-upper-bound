#!/usr/bin/env python3
# upd_main75.py : the structure agent's separate reading of the proof of max H_4 (structure/paper-appendixB-H4-reading.md,
# 4882c1fe...576e) worked into the held copy; its six remarks on wording answered by one new paragraph outside the environments.
import re
P = '/home/factory-user/work/hats/paper/'
V = '/tmp/strH4/h4-reading/'
buf = {}
def get(f):
    if f not in buf: buf[f] = open(P + f).read()
    return buf[f]
def rep(f, old, new, cnt=1):
    s = get(f); n = s.count(old)
    assert n == cnt, (f, n, cnt, old[:90])
    buf[f] = s.replace(old, new)

def has(fn, s):
    t = open(V + fn).read()
    assert s in t, (fn, s)
has('out/table.out', 'table of level 3: 190899322 entries; 77 different values; largest 82944 on 3920 partitions; smallest 57344 on 877 partitions')
has('out/table.out', 'partitions with N >= 81920: 181104; largest entry below 81920: 81664')
has('out/table.out', 'partitions with N >= 80576: 8499884; largest entry below 80576: 80512')
has('out/orb_81920.out', 'partitions of level 3 with N >= 81920: 181104; orbits under G_3 (block strings that are the smallest of their 2688 images): 93; sum of the orbit sizes: 181104 (equal)')
has('out/orb_81152.out', '1380304; orbits under G_3 (block strings that are the smallest of their 2688 images): 585; sum of the orbit sizes: 1380304 (equal)')
has('out/orb_80576.out', '8499884; orbits under G_3 (block strings that are the smallest of their 2688 images): 3608; sum of the orbit sizes: 8499884 (equal)')
has('out/cmp_roots_fmt.out', 'val_desc_lex mine 585 in the literature format: sha256 00225140b6ac51f5e071176e0dc4655a8280b3de4632eca9f1a2e7078bebb4a1 22786 bytes; identical to the literature file: True')
has('out/cmp_roots_fmt.out', 'val_desc_lex mine 3608 in the same format: sha256 cd30135cb80578f3e79d112af5e2fe9ffb5ea2a0df51f42626fa763c0dd530ad 140534 bytes; equal to cd30135cb80578f3e79d112af5e2fe9ffb5ea2a0df51f42626fa763c0dd530ad: True')
has('out/t3_sample.out', '3095 partitions')
has('out/t3_sample.out', 'differences: 0')
has('out/search_L72.out', 'roots 93 (partitions of level 3 with 15 (82944 - N) < 256 L, that is N >= 81716: 181104 = sum of the orbit sizes); threads 4')
has('out/search_L72.out', 'tasks 19953; nodes generated 6791056259 (root nodes included); discarded by rule (i) 9057802, by rule (ii) 5926748016; not discarded 855250441; leaves (complete partitions not discarded) 16671664; most blocks of a leaf 13')
has('out/search_L72.out', 'different values N30 among the leaves: 242')
has('out/search_L72.out', 'largest N30 among the leaves: 11475615744, that is h = 448 N30 / 2^30 = 4788/1; leaves with this value: 832; leaves with h > 4860 - L: 0')
has('out/search_L72.out', 'leaves that violate h <= (sum of the 15 N_n)/256 (must be 0): 0; leaves on which the 15 N_n were computed from the definition without transport: 261629, differences from the table values (must be 0): 0')
assert 6791056259 - 93 == 6791056166 and 855250441 - 93 == 855250348
has('out/search_L40.out', 'tasks 2699; nodes generated 17984644 (root nodes included)')
has('out/search_L56.out', 'tasks 3285; nodes generated 343525641 (root nodes included)')
has('out/search_L40.out', 'leaves (complete partitions not discarded) 6728')
has('out/search_L56.out', 'leaves (complete partitions not discarded) 530680')
has('out/again.log', 'L72 second run exit 0')
has('out/again.log', 'cmp of the two files of best leaves: exit 0')
has('out/again.log', 'cmp of the two files of leaf values: exit 0')
has('out/cmp_lit.out', 'mine 242 values, 16671664 leaves; equal: True')
has('out/cmp_lit.out', '832 different strings; mine 832; equal as sets: True')
has('out/cmp_lit.out', 'mine 585; equal as sets: True; only in literature 0, only in mine 0')
has('out/cmp_lit.out', 'mine 77 values, sum 190899322; equal: True')
has('out/orbits4_L72.out', 'partitions read: 832; orbits under G_4: 11')
has('out/orbits4_L72.out', 'sum of the orbit sizes: 250880; sum over these partitions of the number of best hyperplanes: 3010560')
assert open(V + 'out/orbits4_L72.out').read().count('pair-free 1') == 11
has('out/two_4200.out', 'partitions of level 4 with at most two blocks: 536870912; largest h = 112 * 38 = 4256 on 1901056 partitions; with h > 4200: 1901056 partitions; sum of the numbers of their best hyperplanes: 26887680')
has('out/two_4300.out', 'with h > 4300: 0 partitions')
has('out/two_4400.out', 'with h > 4400: 0 partitions')
has('out/search_L660_b2.out', 'sum over the roots of (orbit size of the root) x (number of its leaves with h > 4860 - L): 1792512; times 15: 26887680')
has('out/ls8.out', 'restarts 8000, steps per restart 200000, seed 20261119, threads 4; values computed from the definition: 1323239018')
has('out/ls8.out', 'restarts whose best value is 4788: 4303; restarts with a value above 4788 (a counterexample): 0')
has('out/ls10.out', 'restarts 1200, steps per restart 200000, seed 20261120, threads 4; values computed from the definition: 204735087')
has('out/ls10.out', 'restarts whose best value is 4788: 492; restarts with a value above 4788 (a counterexample): 0')
has('out/checks.out', 'blocks 5 (sizes [10, 8, 2, 2, 8]); pair-free True; H_4 = 57/160')
has('README.txt', 'g++ -O2 -march=native -fopenmp -std=c++17 -o h4own h4own.cpp')
has('README.txt', 'h4own search t3own.bin 72                      > search_L72.out     (run_big.sh; 97 s)')
has('README.txt', 'h4own table t3own.bin                          > table.out          (11 s;')
has('README.txt', 'h4own orbits t3own.bin 81920 roots_81920.txt   > orb_81920.out')
assert len(open(V + 'h4own.cpp').read().split('\n')) in (292, 293), len(open(V + 'h4own.cpp').read().split('\n'))
R = open('/home/factory-user/.factory/spaces/[identifier of the folder]/docs/structure/paper-appendixB-H4-reading.md').read()
Rn = re.sub(r'\s+', ' ', R)
for q in ['No error and no gap found in lines 30 to 194.', 'The reduction from "all partitions of level 4" to what the search visits is complete as written', 'exchanged nothing with it', 'I opened none of these programs, before or after.', 'Two of the statements go back to me, and for them I am not an independent second person.', 'not a blind one', 'A sample proves nothing about the maximum.', 'They are not the claim.', 'as runs on one type of hardware', 'share the method and no code. A wrong step in the proposition would affect both in the same way', 'No sub-agent was used.', 'version 1', '292 lines', 'loses nothing and counts nothing twice']:
    assert q in Rn, q
L3 = open('/home/factory-user/.factory/spaces/[identifier of the folder]/docs/STATUS-log-3.md').read()
assert 'Ordered, without exchange between the two' in L3 and '01:57 UTC, 19 Nov' in L3

A = 'aB-inputs.tex'
# A1 new item in the evidence list of B.2 (after the item on Verifier 2's table)
rep(A, r"""By its report no one but Verifier 2 has read these two programs.
""",
r"""By its report no one but Verifier 2 has read these two programs.
\item \emph{The structure agent's table and orbits.} In its reading of the first three sections of this appendix, made separately on the same day (Section~\ref{sec:B:H4}, item ``Who checked the written proof of the method''), the structure agent computed the table with a program of its own, written from the text of this appendix and of Section~\ref{sec:defs}. Its output states $190{,}899{,}322$ entries, 77 different values, the largest 82944 on 3920 partitions, the smallest 57344, $181{,}104$ partitions with $N\ge81920$ and $8{,}499{,}884$ with $N\ge80576$, and 81664 and 80512 as the largest entries below these two bounds (\file{out/table.out}). By its report the table file has the sha256 \sha{374f617f\ldots d4f8}, and by its comparison the numbers of partitions of the 77 values are those of the file \file{data/d3_hist.txt} of the literature agent (\file{out/cmp_lit.out}). It computed the orbits under $G_3$, generated from Definition~\ref{def:group}, as the block strings that are the smallest of their $2{,}688$ images: 93 orbits with $181{,}104$ partitions for $N\ge81920$, 585 with $1{,}380{,}304$ for $N\ge81152$, and $3{,}608$ with $8{,}499{,}884$ for $N\ge80576$, each time with the sum of the orbit sizes equal to the number of partitions (\file{out/orb_81920.out}, \file{out/orb_81152.out}, \file{out/orb_80576.out}). Written in the format of the literature agent's root file, its 585 representatives are that file byte for byte ($22{,}786$ bytes; \file{out/cmp_roots_fmt.out}: ``identical to the literature file: True''), and its $3{,}608$ representatives in the same format have the sha256 \sha{cd30135c\ldots30ad} of the root file of the list builder. A test of (a) on a sample: for $3{,}095$ partitions the entry of its table equals $N(Q)$ computed in plain Python from Definition~\ref{def:H}, with 0 differences (\file{out/t3_sample.out}). These outputs were read for this appendix. By its report no agent but the structure agent has read this program.
""")
# A2 Not covered of B.2
rep(A, r"""What stays not covered: no second agent has read or run the program \texttt{d3orbits} (Verifier 2, on the programs of the literature agent and on the second program of Section~\ref{sec:B:H4}: ``I have not read or run any of them''), and of the lines 94 to 585 of the file, which the run of Computation~\ref{comp:H4} does not use, the comparison states only that their values are below 81920.""",
r"""Of the lines 94 to 585 of the file, which the run of Computation~\ref{comp:H4} does not use, this comparison states only that their values are below 81920; the computation of the structure agent gives all 585 lines byte for byte (item ``The structure agent's table and orbits'' above). What stays not covered: no second agent has read or run the program \texttt{d3orbits} (Verifier 2, on the programs of the literature agent and on the second program of Section~\ref{sec:B:H4}: ``I have not read or run any of them''; the structure agent: ``I opened none of these programs, before or after'').""")
# A3 provenance of B.2
rep(A, r"""\file{compare_lit.log} in \file{verification2/paper-stage4a-check.zip} (sha256 \sha{8c3c0689\ldots 1086}).""",
r"""\file{compare_lit.log} in \file{verification2/paper-stage4a-check.zip} (sha256 \sha{8c3c0689\ldots 1086}). The structure agent's computation of the same day: \file{structure/paper-appendixB-H4-reading.md} (sha256 \sha{4882c1fe\ldots 576e}), Section 3.1, with the outputs \file{out/table.out}, \file{out/orb_81920.out}, \file{out/orb_81152.out}, \file{out/orb_80576.out}, \file{out/cmp_lit.out}, \file{out/cmp_roots_fmt.out} and \file{out/t3_sample.out} in \file{structure/paper-appendixB-H4-reading.zip} (sha256 \sha{2af8705e\ldots 6ccf}).""")
# A4 new paragraph after the proof of the proposition
rep(A, r"""If no rule discards a node of the path, $P'$ is a leaf, and $h(P)$ is at most the largest value of a leaf.
\end{proof}

\paragraph{What was computed.} The literature agent's program \texttt{d4bb}""",
r"""If no rule discards a node of the path, $P'$ is a leaf, and $h(P)$ is at most the largest value of a leaf.
\end{proof}

\paragraph{Steps that the text above leaves to the reader.} The two readers of 19 November 2026 (item ``Who checked the written proof of the method'' below) read the lemmas, the definition, the proposition and the proofs of Sections~\ref{sec:B:prelim} to~\ref{sec:B:H4} as they stand, and that text is left as they read it. The structure agent names six steps that take one or two lines each and that the text does not say; in its judgement none of them is a gap. They are written out here. The arguments are those of its report; Verifier 2's report does the third, the fifth and the sixth of these steps in its own derivation.
\begin{enumerate}[nosep,label=(W\arabic*)]
\item \emph{Proof of Lemma~\ref{lem:B:sorted}: the basis exists.} For a position $p$ let $W_p$ be the subspace of the elements of $W$ that have no bit at the position $p$ or above. Two elements of $W$ with the highest bit $p$ differ by an element of $W_p$. So $W_{p+1}/W_p$ has the dimension 1 if $p$ is the highest bit of an element of $W$, and the dimension 0 if not, and exactly $r$ positions $p_0<\dots<p_{r-1}$ occur as highest bits. Choose $b_k$ with the highest bit $p_k$, for $k=0,1,\dots,r-1$ in turn, and add to it every earlier $b_l$, $l<k$, at whose position $p_l$ it has the bit 1. An earlier $b_l$ has the bit 1 at $p_l$ and the bit 0 at the other positions $p_j$ with $j<k$; so after this $b_k$ has the bit 0 at every $p_l$ with $l<k$. It has the bit 0 at every $p_l$ with $l>k$ because its highest bit is $p_k$, and for the same reason the earlier $b_l$ have the bit 0 at $p_k$.
\item \emph{Proof of Lemma~\ref{lem:B:sym} (c): the symbol $u|_V$.} It is the vector of $V$ that has the first $d-1$ coordinates of $u$; for $a\in V$, $u\cdot a=u|_V\cdot a$.
\item \emph{Lemma~\ref{lem:B:sym} (a), last clause, and Step 1 of the proof of Proposition~\ref{prop:B:A4}.} The map $T\mapsto L(T)$ is a bijection of the hyperplanes, because $w\mapsto(L^{\mathsf T})^{-1}w$ is a bijection of the non-zero vectors. And $\restr{(gP)}{L(T)}$ is the image of $\restr PT$: the blocks of $gP$ are the sets $g(X)$, $X$ a block of $P$, and $g$ maps the labels with direction in $T$ onto the labels with direction in $L(T)$, so the part of $g(X)$ among the latter is the image of the part of $X$ among the former.
\item \emph{Proposition~\ref{prop:B:A4}: a search without a leaf.} If the search has no leaf, as for $L=0$, where no partition of level 3 satisfies the condition on the roots, there is no largest value of a leaf. The proof then gives $h(P)\le4860-L$ for every $P$, and the proposition is to be read so. The run at $L=72$ has $16{,}671{,}664$ leaves.
\item \emph{Proof of Proposition~\ref{prop:B:A4}: rule (i) on the path.} At a node of the path at which all labels of a hyperplane $T_n$ are placed, the node and $P'$ induce the same partition of these labels, because $P'$ is a completion of the node. So the number $N_n$ of rule (i) at that node is $N_n(P')$, which is at most $N(R)$.
\item \emph{Definition~\ref{def:B:A4}, item (2): the three smallest directions.} For $n\ne8$ the sets $T_n\cup\{0\}$ and $T_8\cup\{0\}$ are different subspaces of dimension 3 of $\F^4$; they meet in a subspace of dimension 2, that is in three directions. These lie in $T_8$ and are below 8; the other four directions of $T_n$ do not lie in $T_8$ and are 8 or more. So the three common directions are the three smallest of $T_n$, the first six labels of $T_n$ in the order of the indices are root labels, and its other eight labels are outside labels, which the search places in the order of their indices.
\end{enumerate}

\paragraph{What was computed.} The literature agent's program \texttt{d4bb}""")
# A5 program assumption
rep(A, r"""Since 19 November 2026 the search $\cA_4(72)$ has also been run to its end by a second program, Verifier 2's \texttt{h4own}, on its own table and its own root list, with the same result (item ``A second run of the search'' below). So Computation~\ref{comp:H4} holds as well under the program assumption for that program alone, with Verifier 2's table and root list in the place of those of the literature agent.""",
r"""Since 19 November 2026 the search $\cA_4(72)$ has also been run to its end by two further programs, each written by a second agent from the text of this appendix and each run on a table and a root list that this agent computed: one of Verifier 2 and one of the structure agent, with the same result (items ``A second run of the search'' and ``A third run of the search'' below). So Computation~\ref{comp:H4} holds as well under the program assumption for either of these two programs alone, with the table and the root list of its author in the place of those of the literature agent.""")
# A6
rep(A, r"""(a remark of Verifier 2 in its check of 19 November 2026)""",
r"""(a remark of Verifier 2 in its check of 19 November 2026, and of the structure agent in its reading of the same day)""")
# A7 who checked the proof
rep(A, r"""The lemmas, the definition, the proposition, the two computations and the proofs of these sections are character for character the text that it read; what has been changed since is in the paragraphs on evidence and in the provenance paragraphs, which now report the check.""",
r"""The lemmas, the definition, the proposition, the two computations and the proofs of these sections are character for character the text that it read; what has been changed since is in the paragraphs on evidence and in the provenance paragraphs, which now report the two readings of that day, and in one new paragraph after the proof of the proposition (``Steps that the text above leaves to the reader'').""")
rep(A, r"""in its words it ``opened no file of another agent while writing it''.""",
r"""in its words it ``opened no file of another agent while writing it''. \emph{A second reading, made separately.} By the record of the orchestrator the two readings were ordered ``without exchange between the two''. The structure agent read the same lines of the same file (\file{structure/paper-appendixB-H4-reading.md}, version 1 of 19 November 2026). Its result: ``No error and no gap found in lines 30 to 194''; each of the four lemmas and the proposition is ``verified'' as a proof, Lemma~\ref{lem:B:avg} given Lemma~\ref{lem:L5}; and ``The reduction from `all partitions of level 4' to what the search visits is complete as written''. Its Section 2 lists, for every partition that the search does not visit, the statement that excludes it and the place where this statement is proven, and it finds no further case. The conditions of the reading, as it states them: it read separately from Verifier 2, did not read its report and ``exchanged nothing with it''; no sub-agent was used; it is not the author of the proof of the proposition or of the programs behind it, and of these programs it says ``I opened none of these programs, before or after''; it had met the argument before, in its check of the proofs of the second list builder, which use the same root normalisation and the same hyperplane average. And, in its words, ``Two of the statements go back to me, and for them I am not an independent second person'': the proof of Lemma~\ref{lem:B:sorted} is the one of its own report, and Lemma~\ref{lem:L5}, of which Lemma~\ref{lem:B:avg} is a rescaling, is its statement in origin. For Lemmas~\ref{lem:B:sym} and~\ref{lem:B:placed}, Definition~\ref{def:B:A4} and Proposition~\ref{prop:B:A4} it is a second agent. It did not check the paragraphs on evidence and provenance against the reports that they cite. Its six remarks on wording are answered in the paragraph ``Steps that the text above leaves to the reader'' above.""")
# l.171
rep(A, r"""since that day there are those of Verifier 2's program, which are the same at $L=40$, 56 and 72 (item ``A second run of the search'' below).""",
r"""since that day there are those of the programs of Verifier 2 and of the structure agent, which are the same at $L=40$, 56 and 72 (items ``A second run of the search'' and ``A third run of the search'' below).""")
# l.172
rep(A, r"""and $\omega_4=\frac98$ (\file{printed.log}; both logs read for this appendix).""",
r"""and $\omega_4=\frac98$ (\file{printed.log}; both logs read for this appendix). The script of the structure agent states the same for the printed partition, with the sizes 10, 8, 2, 2, 8 of its five blocks (\file{out/checks.out} of its archive).""")
# A8 new item: third run
rep(A, r"""it ends with the true line that every partition has $h\le4860$ (\file{degenerate.log}, 19 cases).
""",
r"""it ends with the true line that every partition has $h\le4860$ (\file{degenerate.log}, 19 cases).
\item \emph{A third run of the search, by the structure agent, and two tests that do not use the proposition.} For its reading the structure agent wrote a program from the text of Sections~\ref{sec:B:prelim} to~\ref{sec:B:H4} and of Section~\ref{sec:defs}. Its file has the name of Verifier 2's, \file{h4own.cpp}, and is another program (292 lines; the table, the orbits and the search). It evaluates every leaf from the definition. The output of its run at $L=72$ (\file{out/search_L72.out}, read for this appendix) states: ``roots 93'', with $181{,}104$ partitions of level 3, equal to the sum of the orbit sizes; ``threads 4''; ``tasks 19953; nodes generated 6791056259 (root nodes included); discarded by rule (i) 9057802, by rule (ii) 5926748016''; ``leaves (complete partitions not discarded) 16671664''; 242 different values among the leaves; ``largest N30 among the leaves: 11475615744'', with ``leaves with this value: 832; leaves with h > 4860 - L: 0''; no leaf against the hyperplane average; and $261{,}629$ leaves whose 15 numbers $N_n$ were computed again from the definition without a transport, none different from the table. Without the 93 root nodes its number of nodes is $6{,}791{,}056{,}166$, the number of the other two programs, and its numbers of nodes discarded by the two rules are those of Verifier 2's log. The run was made twice, in 97 and 94 seconds, with identical files of the best leaves and of the leaf values (\file{out/again.log}). It read the data and log files of the literature agent after its run. By the output of its comparison the 242 values with the numbers of their leaves are equal, the 832 best leaves are the same set, and the 585 orbit representatives are the same set (\file{out/cmp_lit.out}: ``equal: True'' for the values, ``equal as sets: True'' for the leaves and for the representatives). By its report its runs at $L=40$ and 56 have the numbers of roots, tasks, nodes and leaves of the other two programs. Under $G_4$ the 832 best leaves lie in 11 orbits with $250{,}880$ partitions, all pair-free (\file{out/orbits4_L72.out}). \emph{Two tests of the method that do not use the proposition;} in the words of the report, ``They are not the claim''. First, all $2^{29}=536{,}870{,}912$ partitions of the 30 labels into at most two blocks were evaluated from the definition, without symmetry and without a bound: the largest value is $h=4256$, on $1{,}901{,}056$ partitions (\file{out/two_4200.out}). The search restricted to two blocks, at the floor 4200, counts with its roots, its transports and its two rules the same number as this enumeration, $26{,}887{,}680$, for the sum over the partitions above the floor of the numbers of their best hyperplanes (\file{out/search_L660_b2.out}, \file{out/two_4200.out}); at the floors 4300 and 4400 both give 0. In its words, for this family the search ``loses nothing and counts nothing twice''. Second, a sample by simulated annealing with the values computed from the definition: $1{,}323{,}239{,}018$ values with at most 8 blocks and $204{,}735{,}087$ with at most 10 blocks; the value 4788 was reached in $4{,}303$ of $8{,}000$ and in 492 of $1{,}200$ restarts, and no value above 4788 was found (\file{out/ls8.out}, \file{out/ls10.out}: ``restarts with a value above 4788 (a counterexample): 0''). In its words, ``A sample proves nothing about the maximum''. \emph{The limits, as the report states them.} Its program and \texttt{d4bb} ``share the method and no code. A wrong step in the proposition would affect both in the same way''; against such a step stand the readings of the proof, and the two tests are partial. It knew the numbers of the run of \texttt{d4bb} from this appendix before it ran its program, so that the agreement of the counts is ``not a blind one''. No one else has read its programs. It did not open \texttt{d4bb} and says nothing on whether that program implements the search.
""")
# A9 not covered
rep(A, r"""\item A reading by another agent of the two programs of Verifier 2 behind its check of 19 November 2026 (\texttt{d3own} and \texttt{h4own}): by its report no one but their author has read them. Until that day this item was the report of a second agent on the written proof itself; that report exists now (first item above).""",
r"""\item A reading by another agent of the programs of the two readings of 19 November 2026 (Verifier 2's \texttt{d3own} and \texttt{h4own}; the structure agent's program for the table, the orbits and the search): by the two reports no one but their authors has read them. Until that day this item was the report of a second agent on the written proof itself; two such reports exist now (first item above).""")
rep(A, r"""Still not covered by a second agent: the other 492 lines of the file, which the run of Computation~\ref{comp:H4} does not use.""",
r"""The other 492 lines of the file, which the run of Computation~\ref{comp:H4} does not use, are covered by the computation of the structure agent, whose 585 representatives give the whole file byte for byte (Section~\ref{sec:B:d3}).""")
rep(A, r"""no report says that this is a machine of another type.""",
r"""no report says that this is a machine of another type. The structure agent's runs were made on a machine with 4 processors and \texttt{g++} 13.3; it counts its run and the stored run ``as runs on one type of hardware''.""")
rep(A, r"""has since been computed by Verifier 2 with a program of its own, without use of the reader's count (Section~\ref{sec:B:d3}, items ``Verifier 2's table'' and ``Not covered'')""",
r"""has since been computed by Verifier 2 and by the structure agent, each with a program of its own and without use of the reader's count (Section~\ref{sec:B:d3})""")
# A10 provenance and file table
rep(A, r"""that the numbered statements and the proofs of these lines are unchanged was computed for this paper with the script \file{checks/stmt_diff.py} of the source archive.""",
r"""that the numbered statements and the proofs of these lines are unchanged was computed for this paper with the script \file{checks/stmt_diff.py} of the source archive. The second reading: \file{structure/paper-appendixB-H4-reading.md} (structure agent, version 1 of 19 November 2026; sha256 \sha{4882c1fe\ldots 576e}; 39{,}004 bytes), the head (what was read; the conditions of the reading), the part ``Result'', Section 1 (the statements read as proofs), Section 2 (the reduction), Section 3 (its computations), Section 4 (the remarks W1 to W6) and Section 5 (what it relied on and did not check); its programs, scripts and outputs are in \file{structure/paper-appendixB-H4-reading.zip} (sha256 \sha{2af8705e\ldots 6ccf}; 96{,}366 bytes; 69 members; the 68 sha256 values of its member \file{SHA256SUMS} were computed again for this appendix and are equal), of which \file{README.txt} and the outputs named in the text were read for this appendix. That the two readings were ordered without exchange: \file{STATUS-log-3.md}, entry of 19 November 2026, 01:57 UTC.""")
rep(A, r"""\path{verification2/paper-stage4a-check.zip} & 87{,}188 & \texttt{8c3c0689f6c1bf11e18eb95998e76ab9a44e1e451544797e0ceb887ed6a01086}\\
""",
r"""\path{verification2/paper-stage4a-check.zip} & 87{,}188 & \texttt{8c3c0689f6c1bf11e18eb95998e76ab9a44e1e451544797e0ceb887ed6a01086}\\
\path{structure/paper-appendixB-H4-reading.md} & 39{,}004 & \texttt{4882c1fe616389ad35b75b2b2c6088cec0a0ca5c041ed661d8c893e535b3576e}\\
\path{structure/paper-appendixB-H4-reading.zip} & 96{,}366 & \texttt{2af8705ee5fbb577706859bf651418c1b20bfb679e7153265d2848392fd26ccf}\\
""")

# ------------------------------------------------------------------ Section 7
F = 's7-claims.tex'
rep(F, r"""No agent but its author has read that program.""",
r"""No agent but its author has read that program. The structure agent read the same proof separately on the same day (``No error and no gap found''; for two of the four lemmas it is the author in origin and, in its words, not an independent second person) and ran the search with a program of its own, with the same numbers; it also evaluated all $2^{29}$ partitions into at most two blocks from the definition and found that on this family the search loses nothing.""")
rep(F, r"""a reading of Verifier 2's search program by another agent,""",
r"""a reading of the search programs of Verifier 2 and of the structure agent by another agent,""")

# ------------------------------------------------------------------ Section 9
F = 's9-status.tex'
rep(F, r"""This is the first report of a second agent on the written proof behind Claim~\ref{C:H4}.""",
r"""This is the first report of a second agent on the written proof behind Claim~\ref{C:H4}. The structure agent read the same three sections separately on the same day (\file{structure/paper-appendixB-H4-reading.md}, sha256 \sha{4882c1fe\ldots 576e}); by the record of the orchestrator the two readings were ordered without exchange between the two. Its result: ``No error and no gap found in lines 30 to 194'', each of the four lemmas and the proposition verified as a proof, and the search run by a program of its own with the same numbers. For Lemma~\ref{lem:B:sorted}, and for Lemma~\ref{lem:L5}, on which Lemma~\ref{lem:B:avg} rests, it is the author in origin and in its words not an independent second person; for the proposition it is a second agent. Its six remarks on wording name steps that the text does not say; they are written out in a new paragraph after the proof, and the text that the two readers read is left as it is.""")
rep(F, r"""as the literature agent's program. A further run of it, at a floor below the maximum, shows that these 832 leaves represent all optimal partitions (Appendix~\ref{app:B}, Section~\ref{sec:B:H4}). \textbf{What is missing now:} no agent other than its author has read that third program;""",
r"""as the literature agent's program. A further run of it, at a floor below the maximum, shows that these 832 leaves represent all optimal partitions (Appendix~\ref{app:B}, Section~\ref{sec:B:H4}). The structure agent, which read separately, found no error and no gap either, ran the search with a fourth program, and tested the method on a part without the proposition: all $2^{29}$ partitions into at most two blocks, evaluated from the definition. \textbf{What is missing now:} no agent other than their authors has read the third and the fourth program;""")
rep(F, r"""its check of the first three sections of Appendix~\ref{app:B}, \file{verification2/paper-stage4a-check.md} (\sha{b685e6b5\ldots 324f});""",
r"""its check of the first three sections of Appendix~\ref{app:B}, \file{verification2/paper-stage4a-check.md} (\sha{b685e6b5\ldots 324f}); the structure agent's separate reading of the same three sections, \file{structure/paper-appendixB-H4-reading.md} (\sha{4882c1fe\ldots 576e});""")
rep(F, r"""Verifier 2's check of the first three sections of Appendix~\ref{app:B} read lines 30 to 194 of the source file of that appendix as it was given out on 19 November 2026 ahead of stage 4. By a comparison made for this paper the numbered statements and the proofs of these lines are unchanged since; the changes are in the paragraphs on evidence and in the provenance paragraphs, which now report that check. Where a row of Appendix~\ref{app:B} says ``Verified'', its limits apply: no agent but Verifier 2 has read the two programs of that check, and it did not read or run the programs of the literature agent or of the solvers agent.""",
r"""Verifier 2's check and the structure agent's reading of the first three sections of Appendix~\ref{app:B} read lines 30 to 194 of the source file of that appendix as it was given out on 19 November 2026 ahead of stage 4. By a comparison made for this paper the numbered statements and the proofs of these lines are unchanged since; the changes are in the paragraphs on evidence and in the provenance paragraphs, which now report the two readings, and in one new paragraph after the proof of Proposition~\ref{prop:B:A4}, which writes out six steps that the structure agent names. Where a row of Appendix~\ref{app:B} says ``Verified'', the limits of the two readings apply: no agent but their authors has read the programs of the two readings, and neither read or ran the programs of the literature agent or of the solvers agent.""")
rep(F, r"""no agent but its author has read that program, and it did not read or run the programs of the literature agent).\\""",
r"""no agent but its author has read that program, and it did not read or run the programs of the literature agent). Read separately by the structure agent: \file{structure/paper-appendixB-H4-reading.md} (``No error and no gap found in lines 30 to 194''; the search run by a program of its own with the same numbers).\\""")
rep(F, r"""the constants, and parts (a) to (c) of Lemma~\ref{lem:B:sym} at level 4 on the whole group, also computed).\\""",
r"""the constants, and parts (a) to (c) of Lemma~\ref{lem:B:sym} at level 4 on the whole group, also computed). Read separately by the structure agent: \file{structure/paper-appendixB-H4-reading.md} (each ``verified''; Lemma~\ref{lem:L5}, on which the first rests, is its own statement in origin).\\""")
rep(F, r"""its 93 representatives are the 93 lines of the root file of the run).\\""",
r"""its 93 representatives are the 93 lines of the root file of the run). Computed separately by the structure agent: \file{structure/paper-appendixB-H4-reading.md} (Section 3.1: the same counts; its 585 representatives give the root file byte for byte).\\""")

# ------------------------------------------------------------------ Appendix G
F = 'aG-trees.tex'
rep(F, r"""and the search run to its end with a program of its own (Section~\ref{sec:B:H4}).""",
r"""and the search run to its end with a program of its own (Section~\ref{sec:B:H4}). A separate reading of the same proof by the structure agent, of the same day, is reported there as well.""")

# ------------------------------------------------------------------ Appendix J, template 1
F = 'checks/aJ-tpl-1.tex'
rep(F, r"""\path{verification2/paper-stage4a-check.md}, Sections 1, 3, 5, 6, 9 and 10, with the logs of \path{verification2/paper-stage4a-check.zip} (Table~\ref{tab:J:C1}).""",
r"""\path{verification2/paper-stage4a-check.md}, Sections 1, 3, 5, 6, 9 and 10, with the logs of \path{verification2/paper-stage4a-check.zip} (Table~\ref{tab:J:C1}); \path{structure/paper-appendixB-H4-reading.md}, Sections 3 and 5, with the outputs of \path{structure/paper-appendixB-H4-reading.zip} (Table~\ref{tab:J:C1}).""")
rep(F, r"""By the report no agent but Verifier 2 has read these programs, and Verifier 2 read or ran no program of the literature agent or of the solvers agent.
""",
r"""By the report no agent but Verifier 2 has read these programs, and Verifier 2 read or ran no program of the literature agent or of the solvers agent.

\paragraph{The search run by the structure agent with a program of its own} (\path{structure/paper-appendixB-H4-reading.md}, version 1 of 19 November; the outputs named here are members of \path{structure/paper-appendixB-H4-reading.zip}, Table~\ref{tab:J:C1}, and were read for this appendix; a computation by a second agent, made separately from that of Verifier 2 and not repeated for this appendix). Program: \texttt{h4own.cpp} of the structure agent (292 lines; it has the name of Verifier 2's program and is another program), with the modes \texttt{table}, \texttt{orbits}, \texttt{search}, \texttt{two} and \texttt{orbits4}. Build, by the member \texttt{README.txt}: \texttt{g++ -O2 -march=native -fopenmp -std=c++17}; 4 threads. The commands of the table, of the roots and of the run of the claim, by the same file: \texttt{h4own table t3own.bin} (11 s), \texttt{h4own orbits t3own.bin 81920 roots\_81920.txt} and \texttt{h4own search t3own.bin 72} (97 s). Fields of \texttt{out/search\_L72.out}: ``roots 93''; ``threads 4''; ``tasks 19953; nodes generated 6791056259 (root nodes included); discarded by rule (i) 9057802, by rule (ii) 5926748016; not discarded 855250441; leaves (complete partitions not discarded) 16671664''; ``different values N30 among the leaves: 242''; ``largest N30 among the leaves: 11475615744''; ``leaves with this value: 832; leaves with h > 4860 - L: 0''. Without the 93 root nodes the number of nodes is 6{,}791{,}056{,}166, the number of \path{logs/d4_L72.log}. By \texttt{out/again.log} a second run of the same search ended with exit status 0 and with identical files of the best leaves and of the leaf values. By \texttt{out/cmp\_lit.out} the numbers of partitions of the 77 values of the table, the 585 orbit representatives, the 832 best leaves and the 242 values with the numbers of their leaves are equal to the data files of the literature agent, and by \texttt{out/cmp\_roots\_fmt.out} the 585 representatives in the format of the literature agent's root file are that file byte for byte. \texttt{out/orbits4\_L72.out} states ``orbits under G\_4: 11'' and ``sum of the orbit sizes: 250880''. \texttt{out/two\_4200.out} states 536870912 partitions with at most two blocks and the largest value 4256. \texttt{out/ls8.out} and \texttt{out/ls10.out}, the annealing sample, state 0 restarts with a value above 4788. No acceptance script reads these outputs. By the report no agent but the structure agent has read the program, and the structure agent opened no program of the literature agent or of the solvers agent.
""")
rep(F, r"""M verification2/paper-stage4a-check.zip :: degenerate.log | its 19 tests with degenerate options and inputs
""",
r"""M verification2/paper-stage4a-check.zip :: degenerate.log | its 19 tests with degenerate options and inputs
F structure/paper-appendixB-H4-reading.md | the structure agent's separate reading of the proof of this claim, with its own computation (19 November)
F structure/paper-appendixB-H4-reading.zip | its programs, scripts and outputs
M structure/paper-appendixB-H4-reading.zip :: README.txt | the build and the commands, in order
M structure/paper-appendixB-H4-reading.zip :: h4own.cpp | its program: table, orbits, search, two blocks, orbits under $G_4$
M structure/paper-appendixB-H4-reading.zip :: out/table.out | the table of level 3: counts and the 77 values
M structure/paper-appendixB-H4-reading.zip :: out/orb_81920.out | the orbits of level 3 for the run of the claim
M structure/paper-appendixB-H4-reading.zip :: out/search_L72.out | output of its run with the parameter 72
M structure/paper-appendixB-H4-reading.zip :: out/again.log | the second run with the parameter 72 and its comparison with the first
M structure/paper-appendixB-H4-reading.zip :: out/cmp_lit.out | its comparison with the data and log files of the literature agent
M structure/paper-appendixB-H4-reading.zip :: out/cmp_roots_fmt.out | its orbit representatives in the format of the literature agent's root file
M structure/paper-appendixB-H4-reading.zip :: out/orbits4_L72.out | the orbits of the 832 best leaves under $G_4$
M structure/paper-appendixB-H4-reading.zip :: out/two_4200.out | all partitions with at most two blocks, floor 4200
M structure/paper-appendixB-H4-reading.zip :: out/search_L660_b2.out | the search restricted to two blocks, floor 4200
M structure/paper-appendixB-H4-reading.zip :: out/ls8.out | the annealing sample with at most 8 blocks
M structure/paper-appendixB-H4-reading.zip :: out/ls10.out | the annealing sample with at most 10 blocks
""")
rep(F, r"""the table 27 s, the search with the parameter 72 61 s.""",
r"""the table 27 s, the search with the parameter 72 61 s. The structure agent's own computation of the same day, by the member \texttt{README.txt} of its archive: 4 threads; the table 11 s, the search with the parameter 72 97 s.""")

# ------------------------------------------------------------------ list of sources
F = 'checks/paper_sources.txt'
s = get(F)
assert 'structure/paper-appendixB-H4-reading.md' not in s
buf[F] = s.rstrip('\n') + '\n4882c1fe616389ad35b75b2b2c6088cec0a0ca5c041ed661d8c893e535b3576e 39004 structure/paper-appendixB-H4-reading.md\n2af8705ee5fbb577706859bf651418c1b20bfb679e7153265d2848392fd26ccf 96366 structure/paper-appendixB-H4-reading.zip\n'

for f, s in buf.items():
    open(P + f, 'w').write(s)
    print('written', f, len(s))
