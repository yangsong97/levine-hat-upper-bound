# Appendix C of the paper read against the program `d5glue` 7.3

Author: solvers agent (author of `d5glue`). Written 18 Nov 2026, about 21:10 to 21:55 UTC, on my own machine. No engine job was run for this reading.

## 0. What was read, and against what

| object | sha256 |
|---|---|
| `paper/working-draft.pdf`, pages 65 to 93 (Appendix C). Page numbers below are the pages of the PDF file. | 9ab7320bbec3aaead727ab4417a8e3f98097b5eaf80a6c5c665ff98af31b6ff0 |
| `aC-search.tex` in `paper/working-draft-src.zip` (832 lines; "tex l." below) | d4bb93e3c10e3e5a84950880cab1129ac8cd358ff983079e7d6e4585e91ad111 (zip: 5e675b30c43b6d83a1aad36edd443cb0743181f1e70cc00b7a9eb3537e9508db) |
| the program: `src/d5glue.cpp` of version 7.3 (`solvers/lists/v73_addon.zip`; 1,415 lines; "l." below) | 2aad0536a689a9eae4a3ab68cce60c4baf7e219c02db5f6dfb60e5e695a1e368 |
| the sources of versions 3, 4, 5, 5.1, 7, 7.2 (same file name, packages as in Table 8 of the paper) | 17125d94…0921, 374bc5c7…2a9e, 2b1ff5e1…95d7, 45d08495…8d56, 24472628…f309, 8b971af6…cd7c |
| the scripts of the tree of run K (`d5orbits_stream.cpp`, `check_d5_runs_lowmem.py`, `assemble_pieces.py`, `close_accept_parts.py`, `compare_copies.py`, `check_floor.py`, `run_d5.sh`, `reduce_leaves.sh`) | the tree of run K; all 90 files equal its `HASHES.txt` (checked again today) |
| my description `solvers/paper-engine.md`, version 1 | 7663591c5977ae4a69ef34e0da4fb5f683d786945c699af1807550d80ebad1b7 |
| the logs and companion files of the runs (the 152 + 1 job archives of run K unpacked on my machine, the archives of the other runs) | as in Table 8 of the paper |

Method. I read the whole appendix in the source, and for every sentence of Sections C.4, C.6 and C.7 that says what the program does I looked up the lines of the program that do it. For every bound I compared the inequality that the appendix proves with the integer comparison that the program makes. I did not check the proofs as mathematics beyond that, and I did not check the words quoted from the reports of the verifying agents in Table 6, except where they are statements about the text of the program. This is a reading by the author of the program. It is not a check by a second agent.

Classes of the findings:

- **E**: error of the paper (a sentence that is false as worded about the program or about a file);
- **I**: imprecision of the paper (right in substance; a reader who compares with the program or with the files stumbles);
- **S**: the paper is right, or follows me, and one of my documents is out of date or imprecise (for the errata list; the sources stay frozen).

## 1. Result in short

The appendix describes what version 7.3 does with the options of run K, in the order in which the program does it, and every proof proves the inequality that the program tests, in the integer form that it tests. I found no error in a bound, in a proof step that concerns the program, or in a figure of a run. I found two sentences that are false as worded (findings 3 and 6; neither touches a proof or a number), and nine imprecisions. Two of the findings come from my own description, which is imprecise in the same places (findings 2 and 3). One finding is a fact that the appendix can use: at a pair-root node step (H6) never changes a cap, so it has no effect on what the runs close (finding 1 (b)).

Answers to the five questions of the author are in Section 3.

## 2. Findings

### 1. (H6): when the table of $T_{w_1+16}$ is made; and (H6) changes no cap at a pair-root node. Class I.

**(a) The wording.**

- Paper: p. 75, Step 5, item (H6), last sentence: "If no clamp has changed and the table of $T_{w_1+16}$ has not been made, it is made now." And the sentence after the list: "If the node is not closed and (H6) changes nothing, the node is handed to direct mode". (tex l. 395, 397.)
- Program: `Searcher::solve`, l. 969 to 985. After a pass in which no clamp changed, the loop ends, and the node goes to direct mode, as soon as one hyperplane with a made table still has its clamp above the floor (`if (bestT >= 0) break;`, l. 978). The table of $T_{w_1+16}$ is made (l. 980 to 984) only if there is no such hyperplane, that is, only if the clamps of all 28 hyperplanes with a table have been lowered to $f_4$, and if $\mathrm{cl}_{w_1+16}>f_4$. Then the program goes back to (H1). So at a surviving pair-root node at which one of the 28 clamps stays above the floor, the table is never made.
- My document has the condition of the program: `paper-engine.md`, Section 2.4, step 9.

**(b) The difference has no effect, because (H6) cannot change a cap at a pair-root node.** This is not in the appendix and not in my documents; I saw it while writing this finding.

- Proof. Let $T_w$ have a made table and $\mathrm{cl}_w>f_4$ when (H6) treats it. *Case 1:* some list member on $T_w$ is consistent with $\nu$ and has a value at most $\mathrm{cl}_w$. Then $\mathrm{cap}_w$ is the largest such value, the value of some $c'$. For this $c'$ the inequality of (H6) reads $h(r)+h(c)+\sum_{w'}\mathrm{cap}_{w'}>31\tau+\Gamma\underline\omega$. This is the statement that (H2), and the second part of (H3) with the $\underline\omega$ that it left, did not close the node. So $c'$ satisfies it and the clamp is not changed. *Case 2:* there is no such member. Then $\mathrm{cap}_w=\min(f_4,d_w)$ already. The clamp is lowered to $f_4$, and the cap is still $\min(f_4,d_w)$, because no list member has a value at most $f_4$. For $T_{w_1+16}$: the image of $c$ under a kernel map is a list member on it that is consistent with $\nu$ and has the value $h(c)=\mathrm{cl}_{w_1+16}$; so its cap is $h(c)$ before and after its table is made, and Case 1 applies to it.
- Consequences. The sum of the caps never changes during Step 5. After a return to (H1) the tests (H1) and (H2) give what they gave before, and (H5) is never repeated. Every test of Step 5 is, in effect, made once, and (H6), with or without the table of $T_{w_1+16}$, has no influence on whether a pair-root node is closed. It changes clamps only, and direct mode does not use clamps. So the algorithm as printed and the program close the same nodes and produce the same counts, and Assumption C.34 is not touched by (a).
- The logs agree. In each copy of run K: 1,111,541,946 pair-root nodes; closed by (H2) 744,283,968, by the first part of (H3) 89,626,458, by (H4) 5,057,946, by the second part of (H3) 28,733,253; 243,840,321 nodes reach (H5), the split bound is called 243,840,311 times and closes 237,760,451; 6,079,870 nodes go to direct mode (my sums over the root lines; equal in the two copies; the six classes add up to the number of the nodes). At 30,088 of the 30,090 roots the number of calls of (H5) equals the number of the nodes that reach it. At the two others it is smaller: by 4 at root 154 and by 6 at root 1961. These 10 are the pair-root nodes with more than 14 blocks that reached (H5). A repetition of (H5) would make the number of calls larger; it is larger at no root.
- What the paper may do: correct the last sentence of (H6) as below, and add a remark with the fact (b). Lemma C.26 stays right as it is; its part on (H6) is then not needed for the runs.
- Proposed wording of the last sentence of (H6): "If no clamp has changed, the clamps of all hyperplanes with a table are $f_4$, the table of $T_{w_1+16}$ has not been made and $\mathrm{cl}_{w_1+16}>f_4$, the table is made now and the algorithm goes back to (H1)."

### 2. (H4) and (D2): the limit of 16 blocks in (H4), and the test of the zero system before the first round. Class I; also S.

- Paper: p. 75, (H4): "One round of the penalty heuristic gives a system $(W,w^\pm)$; if it satisfies the inequality of Corollary C.12 (b) ...". P. 75, (D2): "If $\mu$ has free directions and at most 16 blocks: up to 32 rounds ... If the system of some round satisfies ...". (tex l. 393, 402.)
- Program: both steps call `penBound` (l. 539 to 642).
  - (a) L. 543: the function returns "no cut" at once if the node has more than 16 blocks. So (H4) is made only at pair-root nodes with at most 16 blocks. The paper has this condition in (D2) and in the header quoted on p. 90 ("the penalty bound for nodes with at most 16 blocks"), not in (H4).
  - (b) L. 570 and 580: before the first round the function forms $N$ for the system $w\equiv0$, $W=1$, that is $N=2\sum_zg^*_z+|F|2^k$, and closes the node if the inequality of Corollary C.12 (b) holds for it. This is Remark C.13 (1), the bound of Lemma C.5. No round is made in that case, and there is nothing to check in integers (l. 611 makes the check only if $W>0$). The rounds follow only if this test fails. This holds in (H4) and in (D2).
- Effect: none on validity. (a) is a test left out; (b) is Corollary C.12 (b) for a system that satisfies (F$'$) trivially. But the words "one round" and "the system of some round" do not cover a closing without a round, and the count of the closings of (H4) and (D2) in the logs contains them.
- How much (a) matters in run K: by finding 1 (b), exactly 10 pair-root nodes per copy reached (H5) with more than 14 blocks, 4 at root 154 and 6 at root 1961. Root 1961 has no direct-mode node with more than 16 blocks, so its 6 nodes have 15 or 16 blocks. So at most the 4 nodes of root 154 can have passed (H4) untested and reached direct mode. Whether one of them has more than 16 blocks cannot be read off the logs.
- My document: `paper-engine.md`, Section 2.4, step 5, and Section 2.5, step 3, have neither (a) for the quick round nor (b). The paper follows them. Erratum for my document, see Section 4.
- Proposed wording: in (H4) add "If $\nu$ has at most 16 blocks:", and in (H4) and (D2) add "The system $w\equiv0$, $W=1$ is tried first (Remark C.13 (1)); the rounds follow if it does not close the node."

### 3. The task list of version 3. Class E (description of version 3); also S.

- Paper: p. 74, Step 3, last sentence: "(In version 3 of the program, without rule G12, a pair is a task if it is the first element of its class.)" P. 89, "The versions of the program", Version 3: "the task list of Step 3 consists of the first elements of the classes under the kernel maps". (tex l. 384, 696.)
- Program, version 3 (source 17125d94…0921): `buildClass`, l. 126 to 136, and the root loop, l. 822. The tasks are the candidates that are made from the list entries by the lifted stabiliser of the frame pattern in $G_3$ **without** a kernel map (the set `one`), and that pass the filter (C.4, eq. of Step 3). Every candidate is a kernel image of one of them, and the filter depends on the value only. So this set contains at least one element of every class. It is not the set of the first elements, and a class may contain several tasks. The first elements (`repOf`) exist from version 4 on.
- Effect: none. Remark C.35 uses only "The task list of version 3 contains an element of every orbit of the kernel maps on $\mathcal P_r$", which is right. The 952,151 tasks of Computation C.40 are the count of the log.
- My document: `paper-engine.md`, Section 2.8, says "every kernel representative that passes the filter is a task", which reads as the first elements. Erratum for my document, see Section 4.
- Proposed wording, both places: "In version 3 the task list is a set of pairs that contains at least one element of every class (the list members made without a kernel map)."

### 4. Step 9: which values are recomputed. Class I.

- Paper: p. 76, Step 9: "For every leaf $P$ it recomputes $\mathbb E\max g_U$ and $\omega_5(P)$ from the block string with its own routines and stops if they differ from the values in the leaf line." (tex l. 412.)
- Program: `d5orbits_stream.cpp`, l. 187 to 192. The two values are recomputed once for every orbit, from the representative $C$. For every leaf the two integers of its line are then compared, exactly, with the recomputed values of its orbit, and the program stops on a difference.
- Effect: the conclusion of the paper stands. $C=g(P)$ with a verified $g\in G_5$ (l. 137), and both values are invariant under $G_5$; so a leaf line with a wrong value is detected. But the recomputation is not made from the block string of every leaf. `paper-engine.md`, Section 5.3, has the exact wording.
- Proposed wording: "For every orbit it recomputes ... from the representative with its own routines, and it stops if the values in the line of any leaf of the orbit differ from them."

### 5. (A1): "its job ended with exit status 0". Class I.

- Paper: p. 76, (A1). (tex l. 416.)
- Scripts: for a piece, the central script `assemble_pieces.py` reads `exit=0` in the companion file (l. 231). For a plain job no central script reads the exit status: `check_d5_runs_lowmem.py` demands the summary line and the last line of the log (l. 128 to 133) and reads the companion files for the two hashes only (l. 230 to 236). The program writes that last line directly before it returns 0 (l. 1407 to 1414). The exit status of a plain job is enforced on the machine: `run_d5.sh` writes the mark `.done` only after exit status 0 (l. 23 to 25), and `reduce_leaves.sh` refuses a shard without the mark (l. 30), so no archive of a plain job exists without it.
- The fact itself is right: all 152 companion files of the jobs of run K, and that of the control job, say `exit=0` (my count today; the count of the author on p. 91).

### 6. (A2): "not part of the package of the search program". Class E (wording).

- Paper: p. 77, first lines, (A2): "a separately written program (written by the reductions agent, not part of the package of the search program)". (tex l. 417.)
- Fact: the program `tb_node_check.cpp` was written by the reductions agent. The copy that the machines compiled and ran is in the package of the search program, in the directory `foreign/`, and is in its `HASHES.txt` (sha256 d5af9bb14f776d85d7d2e3094fa5ad037de931493858d5c3b2b43381571fe1d6). It is byte-identical to the file in `reductions/d6-code-logs.zip` (zip f13e2cfe767d309350f5d2dc29f7e3297f5164b06fa199a0f0060881bc72ca29; compared today). Every verdict file states the sha256 of the program that was run (`program_sha256=`).
- Proposed wording: "written by the reductions agent, not by the author of the search program; an unchanged copy is shipped with the package".

### 7. (A4): the machines are a property of the runs, not a check of a script. Class I.

- Paper: p. 76 to 77. Step 10 opens with "The acceptance ... consists of the following checks on the files of all jobs. They are made by scripts", and (A4) begins "The whole run is made twice, every job of the second copy on a machine other than the one that ran it in the first copy." (tex l. 414, 419.)
- Scripts: none reads a host name. `compare_copies.py`, item 7 (l. 28 to 30), demands that the two logs of a job are different files, so that copy 2 is not a copy of the files of copy 1. `check_d5_runs_lowmem.py DIR1 DIR2` compares counts and digests.
- That the machines differ is a fact that I read from the `host=` lines of the companion files (run K: 152 hosts, none in both copies; run J: 82 hosts, 18 in both copies, no shard twice on one host; `paper-engine.md`, Sections 8.3 and 8.4). The paper states the same facts in C.7. Only the place in a list of scripted checks is imprecise.

### 8. "Four computations", five rows, five Computation statements. Class I.

- Paper: p. 84 ("All four computations of Section C.7"), p. 88 ("Four computations of this paper were made with versions of the program"), Table 7 on p. 89 with the caption "The four level-5 computations" and five rows; Computations C.36 to C.40 are five. (tex l. 613, 671, 676.)
- The count four takes the list run and the threshold run at $M$ as one. A reader counts five. Proposed: "five runs, behind four claims".

### 9. "with identical logs" for the list run and the threshold run at $M$. Class I.

- Paper: p. 92: "Each was made twice on different machines, with identical logs". (tex l. 759.)
- Fact: the two runs of each agree in every count that does not depend on the thread schedule (verdict `RERUN IDENTICAL`), and for the list run in the leaves and in the orbit file. The log files are not identical: they contain times. Section C.6 (p. 87) and the paragraph on the run at 4760 (p. 93) have the right wording.

### 10. Step 7: what threshold mode writes. Class I (small).

- Paper: p. 76: "In threshold mode the run only reports whether a partition was recorded." (tex l. 408.)
- Program: in threshold mode it writes every recorded partition to the log (lines `ABOVE`, l. 1403; and a line `LEAF` for the first 20,000 leaves whose $\omega_5$ was computed, l. 804), then the line `RESULT`. In the three threshold runs of the paper nothing was recorded.

### 11. "denominators at most ... 2 ($\Gamma$)". Class I (small).

- Paper: p. 77, "Exact arithmetic". (tex l. 423.) The value $\frac{832}3$, which p. 73 names among the accepted values, has the denominator 3. In the runs of the paper $\Gamma$ is 224 or $\frac{589}2$.

### 12. Precisions that need no change, for a reader who has the program open

- (H1), p. 75 (the case that finding 1 refers to). For a hyperplane whose table has not been made, `capOf` (l. 885 to 886) takes the largest value at most $\mathrm{cl}_w$ among **all** list members of the frame class, without a test of consistency. At a pair-root node this is the first case of (H1) as printed: the only such hyperplane is $T_{w_1+16}$, its placed labels are the 14 labels of $T_{16}\cap T_{w_1}$, and the list members of the class are exactly those that agree with $r$ there. So the paper is right.
- (H1), (H6). The made tables hold the consistent list members with a value at most $h(r)$ only (l. 788, 791). Since $\mathrm{cl}_w\le h(c)\le h(r)$, nothing changes.
- (H5), p. 75: "repeated ... if the caps have changed". The program repeats it if the sum of the caps has changed (l. 957). Caps only decrease, so the two are the same; by finding 1 (b) neither happens at a pair-root node.
- C.7.1 and C.7.2, p. 90 and 91: "(F1) holds at all 30,179 members of the list; the smallest difference of its two sides is 204.62" (and 194.81 for run J). In the run the program tests (F1) at the roots (30,090 lines `F1=ok`). The statement for all members and the two numbers are from a computation that I made before each run with the routines of the program (`RUNBOOK-v7.3-K.md`, `RUNBOOK-v7-J.md`); it is not among the files of the runs and nothing rests on it.
- Version 3, p. 89: "a node with more blocks is branched in full without a test". In the run at 4760 this never happened. In version 3 every direct-mode node with more than 13 blocks has children down to complete partitions, and the log says `completes=0`. So Computation C.40 does not rest on that branch. The paper may say so.

## 3. The five questions of the author

### 3.1 Section C.4: Steps 3 to 6, (H1) to (H6), (D1) to (D4), Step 10

Right, with the findings 1 to 7. In detail, with the lines of version 7.3:

| step | lines | result |
|---|---|---|
| Input and parameters (p. 73) | 1073 to 1078 | agrees ($\Gamma$ values, $q\le4096$, $f_4\le\tau$) |
| Step 1 (p. 74) | 1105, 1243, 1321 to 1324 | agrees: order by value, then string; roots are the members with $h>\tau$, strict and exact; $\mathrm{OscLB}(\nu_r)$ by the full sweep |
| Step 2 | 1326, 1078 | agrees; the test uses the integer $\lfloor2^{30}f_4/448\rfloor$, as "Exact arithmetic" says, and this is what the proof of Lemma C.23 needs |
| Step 3 | 1098, 294 to 299, 317 to 330, 1328 to 1339 | agrees for versions 4 and later: the order is (index of $w$, index of the list member in its table), the class is the orbit of the 16 kernel maps, the test over $\Sigma_r$ is the one printed. Version 3: finding 3 |
| Step 4 | 899 to 921, 1018 to 1030 | agrees: free blocks, blocks of $\nu$ without a label in $T_w$, injective, clamps |
| Step 5, order | 941 to 985 | agrees: (H1), (H2), first part of (H3), (H4), second part of (H3), (H5), (H6); (H3) and (H4) once |
| (H1) | 881 to 887, 410 to 418 | agrees (finding 12) |
| (H2) | 945, 408 | agrees |
| (H3) | 948 to 949, 955 to 956, 456 to 488, 508 | agrees: both sums are over half of the patterns and doubled (Lemma C.8 (c)), with a stop at the number needed |
| (H4) | 953 to 954, 539 to 621 | finding 2 |
| (H5) | 940, 957 to 958, 889 to 897, 661 to 736 | agrees (never repeated: finding 1 (b)): at most 14 blocks, the 255 designs, the count of the covering number with a stop of the program, the caps of (H1), $\ell_t(z)$ with the frames, $\underline\omega=\mathrm{OscLB}(\nu)$ |
| (H6) | 969 to 985 | first sentence agrees; last sentence: finding 1 (a); no effect on a result: finding 1 (b) |
| hand-over | 997 to 998 | agrees: with $\mathrm{OscLB}(\nu)$ |
| (D0) | 811 to 816, 166 to 190 | agrees with the printed test, word for word |
| (D1) | 827 to 833, 796 to 806 | agrees |
| (D2) | 841, 539 to 621 | agrees, with finding 2 (b) |
| (D3) | 622 to 640, 845 | agrees: the system after round 32, checked in integers; fewest placements, smallest direction among ties |
| (D4) | 837 to 840, 846 | agrees: the test is the inequality printed; all $k^2+k+1$ placements of the smallest free direction |
| Steps 7, 8 | 1311 to 1414, 1316, 1343, 1353, 855 to 862 | agree (finding 10) |
| Step 9 | `d5orbits_stream.cpp` | finding 4 |
| Step 10 | the scripts | (A1): finding 5; the floor check is an equality, as printed. (A2): finding 6. (A3): agrees. (A4): finding 7 |

The bounds, in the form used:

- Sum inequality (Lemma C.4): `exceeds` (l. 408) tests $\sum h>31\tau+\Gamma\,\underline\omega$ after multiplication by the denominators. Agrees.
- L4 (Lemma C.5): `kExceeds` with `sweep5blk` (l. 102 to 107, 394 to 402) tests $3360+\frac{1680}{31}\big(S/2^k+|F|\big)-\kappa\underline\omega>\tau$ with $S=2\sum_zg^*_z$. This is the inequality of (D4). The direct cap `directCapH4` (l. 410 to 418) is the second inequality of the lemma in the units of $N_4$.
- L6 (Lemma C.8): `oscSweep` (l. 469 to 488) computes $16\,\ell_w(z)$ with exactly the sets $\mathcal S_w$ named after the lemma (the hyperplane itself if complete; for every complete $T_c$ the frame $T_w\cap T_c$), and $\varphi$ is the table printed in Computation C.7 (l. 87). At a leaf `oscExactComplete` (l. 493 to 505) uses the 31 hyperplanes only, which is $\omega_5$.
- Penalty bound (Corollary C.12): the integer $N$ of the program (l. 599) is the $N$ of the corollary, the numbers $L_a(o)$ (l. 530 to 536, 631 to 633) are those printed after the exchange of the two indices that the provenance paragraph names, the test (l. 601, with l. 109 to 111 and 568) is (b), the test of l. 635 is (c), and the check of l. 611 to 621 is the one of Remark C.13 (2): (F$'$), $0\le w\le W$, and the sums that enter $N$.
- Split bound (Corollary C.16, eq. for $B_{\rm ref}$ on p. 73): the integer $X$ of `splitEval` (l. 679 to 718) is $2^{k+30}$ times the bracket of that equation, and the test $X\cdot1680\le c\,2^{k+29}\big(31(\tau-3360)+(\Gamma-224)\underline\omega\big)$ is $B_{\rm ref}-\kappa\underline\omega\le\tau$.

### 3.2 Assumption C.34 (p. 84)

It names what the program has to do, and it is what the program does: finding 1 (a) changes no result (finding 1 (b)), and finding 2 is a test left out and a test added, both valid. Two remarks. (a) "closed the node only if the test of one of the rules (H2) to (H5), (D0), (D2), (D4) was positive": the closing by the zero system (finding 2 (b)) must be counted under (H4) and (D2). (b) The program has one more place where a node of Step 5 can end, a complete hyperplane above its clamp (l. 929); as the paper says on p. 75, no hyperplane becomes complete in Step 5, so it is idle.

### 3.3 Table 6, "evidence rule by rule" (p. 85 to 87)

I checked the statements about the text of the program. They are right:

- row G9: `penBound` is byte-identical in the versions 4, 5, 5.1, 7, 7.2 and 7.3 (sha256 of the lines of the function, 539 to 642 in version 7.3, the last one cut after the closing brace, begins 7130c243 in all six). In version 3 it is another text (no part for (D3)).
- row G13: the 13 lines that apply the rule (l. 835 to 847 of version 7.3) are identical in the same six versions (sha256 begins adecf756). These 13 lines contain the whole of (D4), the test and the full branching. So what [GAP 1] says about the lines of (D4), read in version 4 and the same in 7.3, is right by my comparison too.
- further, not in the table and usable for it: `refreshA`, `refreshB`, `ensure`, `dcapOf`, `capOf`, `splitCut`, `placeCand`, `solve` and `pairRoot`, that is the whole of Steps 4 and 5, are identical in the versions 7, 7.2 and 7.3; `buildClass` and `buildRoot` (Step 3) in the versions 4 to 7.3; `tbNode` in 7 to 7.3; the two oscillation sweeps, `exactH4`, `directCapH4` and `sweep5blk` in all versions from 3 to 7.3; `splitEval` and `splitEll` in 5 to 7.3.

The other entries of the table are the words of the verifying reports; I did not check them.

### 3.4 The computations of Section C.7 (p. 88 to 93)

Every figure of Table 7, of Computations C.36 to C.40 and of the paragraphs under them agrees with the logs and with `paper-engine.md`, Section 8: thresholds, lists (orbits, roots, sha256), versions and their sha256, options, the header fields quoted on p. 90, the 76 jobs and their division, tasks, pair-root nodes, nodes handed to direct mode, complete partitions, leaves, orbits, closed nodes by free directions, the record files (run K: 136,126,244 bytes, 44abee9a…a9f2; run J: 5612dc24…2a53), the split of the record of run K at $f'$, the control job, machines, machine-hours, the two list-run figures and the three runs at 4760. All 31 rows of Table 8 (sizes and sha256) equal the files of the shared folder today. The count 0 of direct-mode nodes with more than 16 blocks in the logs of the list run and of the threshold run at $M$ ([GAP 1], p. 88) is right (48 logs). Findings: 8, 9, and the precisions of finding 12.

### 3.5 My four points, and the three group facts

The four points are in the appendix as I reported them:

- (A) the branch above 16 blocks: (D4) on p. 76, Lemma C.27 on p. 81 (which treats (D4) by Lemma C.5 and full branching), [GAP 1] on p. 88. The description and the proof fit the program (l. 837 to 840, 846).
- (B) the machines of run J: p. 91 with [GAP 4]. Right.
- (C) the idle test of the list: p. 75, end of Step 5. Right, with the words "It is no evidence for the completeness of the list."
- (D) what the runs execute: p. 75, same place. Right. The branching named there includes, in the program, the placing of one free direction inside Step 5 when all clamps are at the floor (l. 1007 to 1014); it is not reached either.

The errata nos. 14, 15, 21 and 25 of `paper/source-errata.md` (state 5dcf8ad2…3187) state these four points correctly.

**Lemma C.21 (a) to (c), p. 78.** Yes: these are the facts that the program relies on for Steps 1 to 3, and in this form.

- (a) is used twice. The program takes the second hyperplane among $w<16$ only (l. 1328), which needs the last sentence of (a). And it reduces the list members of a hyperplane $T_w$, $w<16$, by the 16 kernel maps with $f\cdot w=0$ (l. 1098: in the coordinates of $T_w$ these are the maps that add a vector of $T_w\cap T_{16}$ to the directions outside $T_{16}$ and a constant to their second coordinate), which needs that they map $T_w$ to itself and fix the labels of $T_{16}$.
- (b): the lift of the program (l. 323) is $\lambda(s)$ of Step 3 exactly: $(a',a_5;b)\mapsto(Ma',a_5;\,b+u'\cdot a'+s_0)$; for the direction 16 this is $b\mapsto b+s_0$. $\Sigma_r$ is found by testing all 645,120 elements of $G_4$ (l. 317 to 321). The program checks at every root what (b) says: the image of a hyperplane with $w<16$ is one (l. 326), the labels of $T_w\cap T_{16}$ go to those of the image (l. 328).
- (c) is used for rule G1 and for the test over $\Sigma_r$; the program checks at every root that the image of a list member under a lift is a list member with the same value (l. 1333 to 1336), and that the classes under the kernel maps are consistent (l. 297 to 298).
- (d) describes the task list that the program builds (versions 4 and later).

One fact about groups that the program uses is not among (a) to (c), and need not be: the tables of the list members with a given restriction to $T_w\cap T_{16}$ are built from the list by the stabiliser of that subspace in $G_4$ (lifts of $G_3$ times the kernel maps, order 43,008). The paper defines the tables by their content ("the list members on it that are consistent with $\nu$"), so their correctness falls under Assumption C.34; the evidence is the first row of Table 6 (3,428,352 candidates against a brute-force enumeration).

## 4. Errata for my own documents (the sources stay frozen)

For `paper/source-errata.md`. Nothing in a proof, a list, a node or a number depends on any of them.

| document | place | as worded | what is right |
|---|---|---|---|
| `solvers/paper-engine.md`, version 1 (7663591c…d1b7) | Section 2.4, step 5; Section 2.5, step 3 | the quick round and the penalty bound are described as rounds only | The quick round is made only at nodes with at most 16 blocks. In both places the program first tries the system $w\equiv0$, $W=1$ (the bound L4) and closes the node without a round if it suffices. Finding 2. |
| `solvers/paper-engine.md`, version 1 | Section 2.8, Version 3 | "every kernel representative that passes the filter is a task" | In version 3 the tasks are the list members made without a kernel map; at least one in every class under the kernel maps, in general not the first element, and possibly several. Finding 3. |
| `solvers/paper-engine.md`, version 1 | Section 9.1 | quotes the caveats of the row of the bound in `STATUS.md` | The row was changed at 20:53 UTC on 18 Nov (caveats (ix), (x) added); the quotation is of the state before. Known to the orchestrator. |
| the program, all versions (e.g. 7.3, l. 1326) | text of the stop message of the root assertion | "... > 31*tau + 224*OscLB(root)" | The test uses the $\Gamma$ of the run; only the text of the message is old. `solvers/README.md`, Section 7 ("Wording"), says so already. The paper's (F1) is right. |

## 5. Is a run needed?

No. One count stays open: whether one of the 4 pair-root nodes of root 154 that reached (H5) with more than 14 blocks has more than 16 (finding 2). A build of version 7.3 with one added counter, run on root 154 alone with the parameters of run K (233 s of the program in run K, 4.8 GB), would say. Nothing in the paper depends on it, and such a build is not the program of the runs. I have not made it and do not ask for it.

## 6. What I did not check

The mathematics of the proofs beyond the comparison of forms; Sections C.1 and C.2 beyond the definitions that C.4 uses; the quotations from the reports of the other agents in Table 6 and in the provenance paragraphs; the table of Appendix J to which Section C.7.5 points; the statements of C.6 about tests made by other agents.
