# patch-P2b: the test of the branch for nodes with more than 16 blocks, Verifier 2's confirmation of erratum 35, and the items of list 3 of patch-P2 for Appendix C

Written by a helper of the reductions agent, 19 November 2026, 00:15 UTC. Nothing was published; the author's working copy and `/tmp/paper-base` were not touched.

- Patch script: `/home/factory-user/work/hats/audit/patch-P2b.py` (21 `rep` calls). It is applied AFTER `patch-P2.py`: its old strings are the texts as they stand after `patch-P2.py`.
- Input 1: `structure/direct-branch-test.md`, version 1 (31,142 bytes, sha256 61917f759be87da2f0124930dca7b93055a0624dabf01ccccfa764533aade0d1), read completely, with `structure/direct-branch-test.zip` (790,546 bytes, sha256 8b4854e6260e04fd0ff8c9899d7d6ae062291bb67c2dfce1f35f2bc1bba1f230). Both hashes were recomputed from the shared folder and equal the values of the task. The 59 members of the archive have the hashes of its `SHA256SUMS.txt`.
- Input 2: `verification2/paper-stage2-check.md`, version 1 (31,131 bytes, sha256 5f08fda3e7db1a92317bc47f72fa5ffbb977aa5af9ae9d878e30287f2c7a4a55, recomputed), Section 5.
- Input 3: list 3 of `patch-P2-changes.md`, items 2 to 5 and 8, with `solvers/integer-ranges.md`, version 1 (sha256 c8f0231c…f8c3, unchanged), as the source.
- The test of the branch is called everywhere what its report calls it: a test by a second program of the agent that had read the branch, not a test by a second agent. No place says that a second agent has run or read it.
- Words: the report says "cut" and "free vectors"; the paper says "closed" and "free directions". The patch uses the words of the paper and says so once in Appendix C. The report writes m for the number of blocks; the patch writes k, as step (D4) of Appendix C does.

## 0. Test

1. Fresh copy `/tmp/paper-P2b-test` of `/tmp/paper-base`; `python3 patch-P2.py /tmp/paper-P2b-test`, then `python3 patch-P2b.py /tmp/paper-P2b-test`: no assertion fails (each of the 21 old strings occurs exactly once after patch-P2). A second application of `patch-P2b.py` fails at its first `rep`, as it must.
2. Appendix J regenerated (`checks/gen_aJ_docs.py`, then the test-only copy of the generator, `/tmp/P2-gen_aJ_test.py`), then the build with tectonic: **0 Overfull, 0 undefined, 311 pages** (`/tmp/build-P2b-test/main.log`). `checks/labels.py`: 0 duplicate labels, 0 undefined references. `checks/comp_claims.py`: unchanged (37 computations, 37 in the table).
3. Pages: 306 with patch-P2 alone, 311 with both. Bytes added by patch-P2b: `aC-search.tex` 19,365; `s7-claims.tex` 3,247; `s9-status.tex` 3,046; `checks/aJ-tpl-2.tex` 792. `aB-inputs.tex` and `checks/aJ-tpl-1.tex` are not touched.
4. **Appendix J:** the generated `aJ-computations.tex` has 216,869 bytes with patch-P2 alone and 217,756 bytes with both patches, on the same state of the folder: **887 bytes more** (limit of the task: about 2 KB). The details of the test are in Appendix C only.
5. The test-only generator now logs two reports that `checks/aJ-tpl-4.tex` calls absent (`designs/treecheck2p-W-range.md`, `verification2/checker-W-range-scan.md`); the unchanged `checks/gen_aJ.py` stops there. This is with the other helper. The manifest had 708 lines in this test (706 with patch-P2 alone at the same time): the patch adds `structure/direct-branch-test.md` and `structure/direct-branch-test.zip`.
6. The patch does not touch the sentences that the author changes for Claims C1 and C4 (`aB-inputs.tex`, `checks/aJ-tpl-1.tex`, `s7-claims.tex` lines 16 and 31): it changes lines 38 and 48 of `s7-claims.tex`, line 26 of `s9-status.tex`, `aC-search.tex` and `checks/aJ-tpl-2.tex` only.

## 1. Every change, with the old and the new wording in full
### 1. `s7-claims.tex`: Claim C5 (`C:runK`), part (c), "Not covered" (line 38)

Source: `structure/direct-branch-test.md`, version 1, Sections 0, 3, 4, 5, 6 and 7 (limits 1, 3, 4, 8, 9, 10). Replaces "It has not been tested by a second agent" by what the test did and found, and by its limits. The sentence on Verifier 2's report is kept.

Old:

```latex
It has not been tested by a second agent; Verifier 2's report on rule G13 looked at two logs in which the count is 0 and says so.
```

New:

```latex
Verifier 2's report on rule G13 looked at two logs in which the count is 0 and says so. \emph{The test of this branch.} On 18 November 2026 the structure agent, which had read the branch, tested it by computation on the nodes at which the runs used it (a report in version 1; Appendix~\ref{app:C}, Section~\ref{sec:C:evidence}, gives the test in full). The result, in the words of the report: ``Nothing was found.'' Root 154 was run again alone under the options of run J and of run K, with the binaries of the runs and with copies to which a patch adds the writing of every node of the branch; the 64 fields of the root line that are not times equal the published logs of both copies of each run, among them the count 40{,}202. In each run every one of the 40{,}202 nodes was then checked by programs of the structure agent in exact arithmetic: it is a legal node, the sum of the engine is right, and the decision of the engine to close the node or not is the decision of the rule, with 0 differences in both. 40{,}072 nodes are closed and 130 are not; 45 of the closings in run K and 33 in run J need the term with the inherited bound of $\omega_5$, and the smallest margins of a closing are $\frac{32137}{31744}$ and $\frac{52817}{31744}$. The children of the 130 nodes that are not closed are exactly the $k^2+k+1$ placements at a node with $k$ blocks, 40{,}198 children, and each was processed. Of the completions of the closed nodes a sample was evaluated (13{,}262{,}666 in run K and 13{,}260{,}886 in run J), with the exact $\omega_5$ on 4{,}000 of them in each run and a greedy search on 2{,}000 nodes in each run: no inequality is violated, and no completion is above the threshold. On two other roots (922 and 1306) the list of the leaves is identical for the limits 16, 14, 12 and 10 of the option that sends a node into the branch; at the limit 10 the branch takes 425{,}959 and 15{,}005{,}853 nodes. On root 922 at the limit 10 the same checks on the 425{,}959 nodes gave 0 differences, and all completions of the 532 closed nodes with two free directions and of 300 of the 2{,}946 with three were evaluated (10{,}403{,}356 and 877{,}558{,}642): none is above the threshold. \emph{Limits of the test,} as the report states them. Under root 154 no closed node has fewer than 5 free directions, so the completions of a closed node could not all be listed there; that none of them is a leaf rests on the two proven inequalities (Lemma~\ref{lem:C:L4} and the inherited bound of $\omega_5$) and on the check, at every node, of the number that the engine compares with the threshold. Only nodes with 17 to 20 blocks and 5 to 7 free directions occur, and only under this one root. Complete partitions below nodes of the branch were tested only at 11 to 16 blocks. That all 40{,}202 nodes of run K lie under root 154 the structure agent saw in the logs of shard 26 only and took otherwise from the document of the author of the engine. What was checked is what the patch wrote out. And: ``The reader of the branch and the author of the test are the same agent: this is a test by a second program, not by a second agent''; no second agent has run or read the test.
```

### 2. `s7-claims.tex`: Claim C7 (`C:runJ`), part (c), "Not covered" (line 48)

Source: `structure/direct-branch-test.md`, version 1, Section 3 (the two runs do not visit the same nodes: 29,998 common, 10,204 and 10,204) and Section 3, table of the runs R1 and R2 (binary of run J). The words "the same 40{,}202 nodes" were open to a wrong reading (list 4, item 1).

Old:

```latex
\emph{Not covered:} one engine; the branch for nodes with more than 16 blocks, as in Claim~\ref{C:runK} (the same 40{,}202 nodes in each copy);
```

New:

```latex
\emph{Not covered:} one engine; what the test of the branch for nodes with more than 16 blocks does not cover, as in Claim~\ref{C:runK} (40{,}202 nodes in each copy, under the same root as in run K; the test was made for run J with the binary and the threshold of run J; by it 29{,}998 of these nodes are nodes of run K as well and 10{,}204 are not);
```

### 3. `s9-status.tex`: Section 9.2, the item on the 40,202 nodes (line 26)

Source: `structure/direct-branch-test.md`, version 1, Sections 0, 3, 4, 5, 6 and 7. Replaces the last two sentences of the item ("It has not been tested by a second agent ... was running when this draft was closed"). The task allows this item although it is not `it:engine`.

Old:

```latex
It has not been tested by a second agent: none of the structure agent's test logs has a node of this kind. A test on the root concerned was ordered on 18 November 2026 and was running when this draft was closed.
```

New:

```latex
Until 18 November 2026 it had not been tested: none of the structure agent's earlier test logs has a node of this kind. On that day the structure agent tested it, at the order of the orchestrator, by computation on the nodes that occurred (a report in version 1; Appendix~\ref{app:C}, Section~\ref{sec:C:evidence}, gives the test in full). It ran the root concerned again alone, under the options of run J and of run K, with the binaries of the runs and with copies to which a patch adds the writing of every node of the branch; the 64 fields of the root line that are not times equal the published logs of both copies of each run. In each run it checked every one of the 40{,}202 nodes with programs of its own in exact arithmetic: the node is legal, and the sum and the decision to close the node are those of the engine, with 0 differences (40{,}072 nodes are closed, 130 are not; 33 closings in run J and 45 in run K need the term with the inherited bound of $\omega_5$; the smallest margins are $\frac{52817}{31744}$ and $\frac{32137}{31744}$). The children of the 130 nodes that are not closed are exactly the placements that the rule prescribes, 40{,}198 children, and each was processed. Of the completions of the closed nodes it evaluated a sample (13{,}260{,}886 and 13{,}262{,}666 completions), computed the exact $\omega_5$ on 4{,}000 of them in each run and made a greedy search on 2{,}000 nodes in each run: no inequality is violated, and no completion is above the threshold (the largest value of $\unit H_5$ found is 4677.065). The complete partitions of the two runs under this root (560 and 5{,}886; none of them below a node of the branch) are evaluated as the engine evaluates them. On two other roots the list of the leaves is identical for the limits 16, 14, 12 and 10 of the option that sends a node into the branch (at the limit 10 the branch takes 425{,}959 and 15{,}005{,}853 nodes); on one of them, at the limit 10, all four checks were made on the 425{,}959 nodes with 0 differences, and all completions of the 532 closed nodes with two free directions (10{,}403{,}356) and of 300 of the 2{,}946 with three (877{,}558{,}642) were evaluated: none is above the threshold. In the words of the report: ``Nothing was found.'' Its limits, as it states them: under the root of the runs no closed node has fewer than 5 free directions, so that the completions of a closed node could not all be listed there; that none of them is a leaf rests on the two proven inequalities behind the branch (Lemma~\ref{lem:C:L4} and the inherited bound of $\omega_5$) and on the check, at every node, of the number that the engine compares with the threshold. Only nodes with 17 to 20 blocks and 5 to 7 free directions occur, and only under one root. Complete partitions below nodes of the branch were tested only at 11 to 16 blocks. That all 40{,}202 nodes of run K lie under this root the structure agent saw in the logs of one shard only and took otherwise from the document of the author of the engine. The values that were checked are those that the patch wrote out. And: ``The reader of the branch and the author of the test are the same agent: this is a test by a second program, not by a second agent.'' No second agent has run or read the test.
```

### 4. `aC-search.tex`: Section C.4, "Input and parameters" (line 364)

Source: `solvers/integer-ranges.md`, version 1, Section 3 ("Version 3 against 7.3"). Item 5 of list 3 of patch-P2. The sentence in parentheses is about the program, not about the algorithm; no definition changes.

Old:

```latex
(the program accepts $\Gamma\in\{224,\frac{832}3,290,\frac{589}2\}$ only)
```

New:

```latex
(the program accepts $\Gamma\in\{224,\frac{832}3,290,\frac{589}2\}$ only; its version 3 accepts more values, see the paragraph ``The versions of the program'' in Section~\ref{sec:C:runs})
```

### 5. `aC-search.tex`: Step 9 (line 416), the sentence in parentheses

Source: `solvers/integer-ranges.md`, version 1, Section 5, place S5 (lines 191 and 192 of the orbit programs; tested). Item 4 of list 3 of patch-P2. The description of the step is unchanged; the addition is a limit of the program.

Old:

```latex
(Both values are invariant under $G_5$, Lemma~\ref{lem:O}; so a leaf line with a wrong value is found.)
```

New:

```latex
(Both values are invariant under $G_5$, Lemma~\ref{lem:O}; so a leaf line with a wrong value is found. The program has one limit here, place S5 of Section~\ref{sec:C:evidence}: it does not limit the number of blocks that a leaf line states, and a constructed line in which this number is raised by 128 passes the comparison; the orbit file is written from the recomputed values only and stays the same. The lines of the runs come from the search program, which stops above 34 blocks.)
```

### 6. `aC-search.tex`: Step 10, check (A1) (line 420), end of the item

Source: `solvers/integer-ranges.md`, version 1, Section 2.5, place S1. Item 3 of list 3 of patch-P2. One sentence in parentheses about the script; the check as described is unchanged.

Old:

```latex
The floor in the header is the floor registered for the list.
```

New:

```latex
The floor in the header is the floor registered for the list. (The script of this check takes the number of the roots from the header of the logs and does not read the list file; what follows from this is said in Section~\ref{sec:C:evidence}, place S1, and in Remark~\ref{rem:C:accept}.)
```

### 7. `aC-search.tex`: paragraph "Exact arithmetic" (line 433)

Source: `solvers/integer-ranges.md`, version 1, Section 3 (line 652 of version 3). Item 5 of list 3 of patch-P2.

Old:

```latex
and 3 ($\Gamma$; 1 or 2 in the runs of this paper);
```

New:

```latex
and 3 ($\Gamma$; 1 or 2 in the runs of this paper; version 3 accepts a denominator up to 4096 for $\Gamma$, and the run made with it has $\Gamma=224$);
```

### 8. `aC-search.tex`: provenance of Section C.4 (line 436), after the confirmation by the author of the program

Source: `verification2/paper-stage2-check.md`, version 1, Section 5, second item ("No. 35 ... confirmed by reading the source"; "The conclusion still follows [verified]"; "Not checked: the two margins 204.62 and 194.81 of the erratum (they are not needed for the conclusion), and whether a log of a run shows the abort (none is reported)"). One sentence, as ordered. This is a confirmation by a second agent.

Old:

```latex
and tests \eqref{eq:C:F1} with it at every root (lines 1326, 1273, 1104 and 819).
```

New:

```latex
and tests \eqref{eq:C:F1} with it at every root (lines 1326, 1273, 1104 and 819). A second agent has confirmed the same by reading the source: Verifier 2, in its check of stage 2 of this paper (\file{verification2/paper-stage2-check.md}, version 1, Section 5, on entry 35 of the list of errata), read the lines 1078, 1326 and 408 of version 7.3 and the lines 1028 and 1273 of version 7, found that the program tests the inequality with $c_0$ in the place of $f_4$, and verified that the conclusion still follows, by the argument of the paragraph ``Exact arithmetic'' (a value that is at most $f_4$ is at most $c_0$); it did not check the two differences 204.62 and 194.81 of Section~\ref{sec:C:runs}, which the conclusion does not need, nor whether a log of a run shows a failed assertion.
```

### 9. `aC-search.tex`: Remark `rem:C:accept` (line 636)

Source: `solvers/integer-ranges.md`, version 1, Section 2.5, place S1, and Section 4. Item 2 of list 3 of patch-P2. A remark made precise; the mark [R C.15] and the rest of the remark are unchanged.

Old:

```latex
all roots and all tasks treated, no failed root assertion, all jobs ended. Check (A1) reads them off the logs.
```

New:

```latex
all roots and all tasks treated, no failed root assertion, all jobs ended. Check (A1) reads them off the logs, with one precision for the program: the script of (A1) takes the number of the roots from the header of the logs and does not read the list, so that it shows that every root that the program counted was treated. That these are all roots of the list follows from a comparison of the header with the list file. This comparison is not a part of the acceptance; the author of the program made it for every run of this paper from the published archives (Section~\ref{sec:C:evidence}, place S1 and Table~\ref{tab:C:lists}).
```

### 10. `aC-search.tex`: Table `tab:C:evidence`, row "G10, (D3), (D4): direct mode" (line 679)

Source: `structure/direct-branch-test.md`, version 1, Sections 0 and 7. Third column: the test is added. Fourth column: "(D4): read only. No test ..." is replaced by the limits.

Old:

```latex
Read in versions 3 and 4. The package's direct tests (brute force at nodes with 2 and 3 free directions). & (D4): read only. No test of a second agent reaches a node with more than 16 blocks. The branch was used at 40{,}202 nodes per copy of runs K and J, all under root 154 ([GAP 1]).\\
```

New:

```latex
Read in versions 3 and 4. The package's direct tests (brute force at nodes with 2 and 3 free directions). (D4) was tested by the structure agent on 18 November 2026 with programs of its own: all 40{,}202 nodes of the branch under root 154, in run J and in run K, with 0 differences in the sum, in the decision and in the children; the leaves of two other roots are the same for the limits 16, 14, 12 and 10 of the option \texttt{penmaxm} (paragraph ``The test of step (D4)'' below). & (D4): the test is by the agent that had read the branch, with a second program; no second agent has run or read it. Under root 154 the completions of a closed node were sampled, not listed. Above 16 blocks only nodes with 17 to 20 blocks and 5 to 7 free directions occur, under one root ([GAP 1]).\\
```

### 11. `aC-search.tex`: Section C.6, new paragraph "The test of step (D4) on the nodes of the runs", placed before "What none of this covers"

Source: `structure/direct-branch-test.md`, version 1, read completely: the paragraph "What kind of evidence this is" and Sections 0 to 7. All ten items of its Section 7 are given. The sentence in parentheses in item (8) is from `solvers/integer-ranges.md` (list 3, item 2).

Old:

```latex
\paragraph{What none of this covers.}
```

New:

```latex
\paragraph{The test of step (D4) on the nodes of the runs.} On 18 November 2026 the structure agent tested, at the order of the orchestrator, the branch of the program for step (D4) on the nodes at which runs J and K used it (\file{structure/direct-branch-test.md}, version 1; the programs, the logs and the two dumps of root 154 are in \file{structure/direct-branch-test.zip}). The report says what kind of evidence this is: ``A test by computation on the nodes that occurred. The checks are made by my own programs, written from the definitions; they contain no line of the engine. The test is not a proof, and it does not replace the reading of the code. The reader of the branch and the author of the test are the same agent: this is a test by a second program, not by a second agent.'' Its result: ``Nothing was found. In every comparison the engine and my programs agree; no cut node has a pair-free completion above the threshold among the completions examined; no child is missing.'' The report says ``cut'' where this appendix says closed, and ``free vectors'' for free directions. Every number below is marked in the report as computed, in exact integer or rational arithmetic, with the log named.

\emph{The branch as the report reads it} (function \texttt{directNode}: lines 825 to 866 of the source of version 7.3, lines 796 to 830 of version 7). A direct-mode node enters the branch if it has more blocks than the option \texttt{penmaxm} states (16 in runs J and K; the program refuses a larger value) or more than 8 free directions, which does not occur when direct mode starts at 8 free directions. The node is counted (field \texttt{dnopen} of the root line), and the program stops if it has more than 30 blocks. It is closed if and only if the number on the left of the test of (D4) is at most $\tau$, decided in 128-bit integers; otherwise its children are the $k^2+k+1$ placements of the smallest free direction. This is step (D4). The report names two properties that make the branch right: every pair-free completion of a closed node has $K_5\le\tau$, and every pair-free completion of a node that is not closed is a completion of exactly one child. It proves the second as the proof of Lemma~\ref{lem:C:direct} does, and the first from two statements that are proven elsewhere: Lemma~\ref{lem:C:L4}, and that the number $\underline\omega$ that the node inherits is a lower bound of $\omega_5$ for every completion (the hypothesis of Lemma~\ref{lem:C:direct}). By its comparison of the two sources the function of the test, the function of the sum and the leaf test are the same text in the versions 7 and 7.3, and the two functions of direct mode differ only by the eight lines of version 7.3 that hand a child over to another thread.

\emph{Root 154 run again.} Root 154 of shard 26, a list member with 10 blocks and the value 4767.875, was run alone four times on 4 threads, with the commands of the runs and the selection of this one root: under the options of run J with the binary of the run (version 7) and with a binary of version 7 with a dump patch, and under the options of run K with the binary of the run (version 7.3; its sha256 is the one of Section~\ref{sec:C:runs}) and with a binary of version 7.3 with the same patch. The patch adds a helper of ten lines and four write statements; by the report it changes no rule and no counter (read, and computed from the equal counters). It writes a line for every node at the entry of the branch (the 62 labels, the numbers of blocks and of free directions, the inherited bound, the sum of the engine, and the value of the expression of the test, which the patch evaluates a second time), a line for every child of a node of the branch that is not closed, and a line for every complete partition of direct mode. In all four runs the header line and all 64 fields of the line of root 154 that are not times equal those of the published log of shard 26 of both copies of the run: 1{,}464{,}515 pair-root nodes, 560 complete partitions in run J and 5{,}886 in run K, no leaf, no node closed by rule (TB), and \texttt{dnopen=40202}. The dumps have 40{,}202 lines of nodes, 40{,}198 lines of children, and 560 and 5{,}886 lines of complete partitions.

\emph{The nodes of the branch.} In each run the 40{,}202 nodes are different from each other. They have 17 to 20 blocks and 5, 6 or 7 free directions: 4 nodes with 7 free directions and 17 blocks, at which the branch is entered; 1{,}228 nodes with 6 free directions (1{,}088, 136 and 4 with 17, 18 and 19 blocks); and 38{,}970 nodes with 5 free directions (32{,}096, 6{,}460, 406 and 8 with 17, 18, 19 and 20 blocks). These counts are the same for the two runs, but the nodes are not: 29{,}998 nodes occur in both runs, 10{,}204 only in run J and 10{,}204 only in run K. On the common nodes the numbers of the engine and its decision are the same in both runs. The inherited bound $\underline\omega$ is $\frac{805}{512}$ at every one of these nodes.

\emph{The four checks at root 154,} each made for run J and for run K. (i) \emph{Nodes and decision.} Every one of the 40{,}202 nodes is a legal node (no direction with exactly one placed label, no direction with both labels in one block, the blocks numbered without a gap, the numbers of blocks and of free directions as written) with more than 16 blocks. The sum of the engine equals the sum over all $2^k$ sets of blocks that the structure agent's program computes: 0 differences. The decision of the engine equals the decision of the test of (D4), made in exact fractions: 0 differences. 40{,}072 nodes are closed and 130 are not (the 4 nodes with 7 free directions and 126 with 6). 33 of the closings in run J and 45 in run K need the term with $\underline\omega$: without it the number is above $\tau$. Over the closed nodes the smallest difference between $\tau$ and the number of the test is $\frac{52817}{31744}=1.6638$ in run J and $\frac{32137}{31744}=1.0124$ in run K. (ii) \emph{Children.} For every one of the 130 nodes that are not closed, the set of the children that the engine wrote is the set of all $k^2+k+1$ placements of the smallest free direction, as the structure agent's program lists them; these are $4\cdot307+118\cdot307+8\cdot343=40{,}198$ children, and every one of them occurs again as a node of the dump. (iii) \emph{Completions of the closed nodes.} No closed node has fewer than 5 free directions, so that a closed node has more than $10^{12}$ pair-free completions, and they cannot all be evaluated. Three things were done. For every closed node, one placement of each free direction but the last was drawn at random, and all placements of the last were evaluated: 13{,}260{,}886 completions in run J and 13{,}262{,}666 in run K. No node has a completion that violates the inequality of Lemma~\ref{lem:C:L4}, and no completion has $\unit H_5>\tau$ (the largest values are 4580.794 and 4581.057). For 4{,}000 of these completions in each run, chosen at random, $\omega_5$ was computed exactly: none is below the inherited bound, and none has $K_5>\tau$. For 2{,}000 closed nodes in each run, the 1{,}000 with the smallest margins and 1{,}000 chosen at random, a greedy search looked for a completion with a large value: no result violates Lemma~\ref{lem:C:L4}, none has $\unit H_5>\tau$ or $K_5>\tau$, and the largest $\unit H_5$ found is 4677.065. (iv) \emph{Complete partitions.} For the 560 and 5{,}886 complete partitions of the dumps the number of blocks, the sum and the decision of the engine equal the exact values of two programs of the structure agent, which use two different formulas; none is above $\tau$ (largest $K_5$: 4721.064). None of these partitions lies below a node of the branch, because every node of the branch with 5 free directions is closed. They test the leaf test, which the branch shares with the rest of direct mode.

\emph{Two other roots with a smaller limit.} With a smaller value of the option \texttt{penmaxm} the nodes of direct mode with more blocks than this value go into the branch instead of the penalty bound, and the leaves of a root must not depend on the value. The roots 922 and 1306 of shard 26, which have 6 and 7 blocks and 9{,}579 and 26{,}162 leaves, were run alone with the binary and the options of run K and with the limits 16, 14, 12 and 10. For each root the sorted file of the leaves is identical for the four limits. At the limit 10 the branch takes 425{,}959 nodes under root 922 and 15{,}005{,}853 under root 1306 (at the limit 12: none and 3), and more complete partitions are reached, with the same leaves. In the words of the report, ``on these two roots the branch loses no leaf that the penalty bound keeps and adds none''. Smaller limits were not tried, and the branch cannot be tested in this way on nodes with more than 16 blocks, because the option is at most 16.

\emph{Root 922 at the limit 10.} The structure agent added this part because under root 154 no closing can be checked on all completions. Under root 922 at the limit 10 the branch has nodes with 11 to 16 blocks and 1 to 7 free directions. With the dump patch the run gave 425{,}959 nodes of the branch and 122{,}434 complete partitions; its root line equals that of the binary of the run at the same limit in all 63 fields that are not times. Checks (i), (ii) and (iv) gave 0 differences on all of them: 422{,}785 nodes are closed (69 of the closings need the term with $\underline\omega$; the smallest margin is $\frac{571}{7936}=0.0720$) and 3{,}174 are not; their 442{,}786 children are exactly the prescribed placements, and 16{,}963 of the children are complete partitions; 9{,}579 of the complete partitions have $K_5>\tau$ by the values of the structure agent, which is the number of leaves of the engine. For check (iii), \emph{all} pair-free completions were evaluated for all 532 closed nodes with two free directions (10{,}403{,}356 completions) and for 300 of the 2{,}946 closed nodes with three (877{,}558{,}642 completions; the 150 nodes with the smallest margins and 150 at random): none violates Lemma~\ref{lem:C:L4}, and none has $\unit H_5>\tau$. The closed nodes with four and five free directions, among them those with the smallest margins of all (0.41 and 0.07), and the other closed nodes with three were tested only by samples and by a greedy search on all 422{,}785 closed nodes (largest $\unit H_5$ found: 4712.722, where $\tau=4722.701$).

\emph{What the test does not cover.} Section 7 of the report lists ten items.
\begin{itemize}[nosep]
\item[(1)] All completions of a closed node under root 154. No closed node there has fewer than 5 free directions. Check (iii) is a sample of about 330 completions for each node and a greedy search on 2{,}000 of the 40{,}072 nodes. That no completion of these nodes is a leaf rests on Lemma~\ref{lem:C:L4} and on the inherited bound, which are proven, and on check (i), which shows that the engine evaluates the number of the test correctly at every one of the nodes.
\item[(2)] The inherited bound of $\omega_5$. It is an input of the branch, computed at the ancestors of the node by other parts of the engine. It was compared with the exact $\omega_5$ only on the completions that were examined.
\item[(3)] Complete partitions below nodes of the branch with more than 16 blocks. None exists under root 154. This path is tested only at 11 to 16 blocks, under the roots 922 and 1306.
\item[(4)] Other numbers of blocks and of free directions above 16 blocks. The nodes that occur have 17 to 20 blocks and 5, 6 or 7 free directions, and only root 154 has such nodes. ``The code of the branch does not distinguish block counts above \texttt{penmaxm}, but this is reading, not test.''
\item[(5)] All completions of the closed nodes with 4 or 5 free directions under root 922, and of 2{,}646 of the 2{,}946 with 3: samples and the greedy search only.
\item[(6)] Root 1306 at the limit 10: only the lists of the leaves were compared; the 15 million nodes were not written out.
\item[(7)] Parts of the code that these runs do not take: the planted mode, the option that switches rule G13 off (the branch then has no test), the stop at more than 30 blocks, the case of more than 8 free directions, and nodes closed by rule (TB) below a node of the branch (none occurs).
\item[(8)] The other shards of run K. That all 40{,}202 nodes of run K lie under root 154 the structure agent saw in the logs of shard 26 only and took otherwise from the description of the engine by its author; for run J it saw it in all logs. (By the report of the author of the engine on its integer ranges, Sections 2.4 and 3, the 40{,}202 nodes of each copy of each run are at root 154, measured from the logs of all jobs; [GAP 1] below names two counts made for this paper.)
\item[(9)] Who tested. ``One agent, the one who had read the branch. No second agent has run or read this test.''
\item[(10)] The dumps are what the patch sees. The values in the lines of the nodes are computed by the patch with the engine's own functions for the sum and for the test; what the structure agent's programs check is that these values are right. That the binary without the patch computes the same is supported by the equality of all counters and leaves, and is not shown line by line.
\end{itemize}

\paragraph{What none of this covers.}
```

### 12. `aC-search.tex`: "What none of this covers", first item (line 780 after both patches)

Source: `structure/direct-branch-test.md`, version 1, Sections 3, 5 and 6. The sentence said that tests with an independent reference reach roots of the top level and nodes with at most 3 free directions only; root 154 is not of the top level (value 4767.875), and the nodes of the branch have 5 to 7 free directions.

Old:

```latex
and nodes with at most 3 free directions (G13).
```

New:

```latex
and nodes with at most 3 free directions (G13); the test of step (D4), by the agent that had read the branch, reaches the nodes of the branch under root 154 and, with a smaller limit, under the roots 922 and 1306.
```

### 13. `aC-search.tex`: [GAP 1], first sentence

The task: cite the sentence of the code check as entry 21 of the list of errata. The mark [GAP 1] and its number are kept.

Old:

```latex
the structure agent's code check of version 4 (``None occurs in the published runs''), which was true
```

New:

```latex
the structure agent's code check of version 4 (``None occurs in the published runs''; entry 21 of the list of errata, \file{paper/source-errata.md}), which was true
```

### 14. `aC-search.tex`: [GAP 1], the sentence on tests

Source: `structure/direct-branch-test.md`, version 1, first paragraph ("At the time of that reading no published run had entered it, and it had not been tested by a second agent").

Old:

```latex
No test of a second agent exercises the branch: none of the test logs of the structure agent has a node of this kind.
```

New:

```latex
Before 18 November 2026 no test of a verifying agent exercised the branch: none of the test logs of the structure agent's code checks has a node of this kind.
```

### 15. `aC-search.tex`: [GAP 1], last sentence: what the test closes and what stays open

Source: `structure/direct-branch-test.md`, version 1, Sections 0, 4, 5 and 7 (limits 1, 2, 3, 4, 9, 10). The mark stays; the gap is narrowed, not closed.

Old:

```latex
A test of the branch on root 154 by the structure agent (\file{structure/direct-branch-test.md}) was ordered and was not available when this draft was closed.
```

New:

```latex
The structure agent has since tested the branch on these nodes (\file{structure/direct-branch-test.md}, version 1; paragraph ``The test of step (D4) on the nodes of the runs'' above). \emph{What the test closes:} at every one of the 40{,}202 nodes of run J and of run K the program computed the sum and took the decision of (D4) as the structure agent's own programs do in exact arithmetic; at every node that it did not close it made exactly the children that (D4) prescribes and treated each of them; and on two other roots, at 11 to 16 blocks, the branch gives the leaves that the penalty bound gives. So what Assumption~\ref{ass:C:program} says about (D4) was compared with a second program at every node at which the runs used the branch. \emph{What stays open,} by the limits that the report states: the test is by the agent that had read the branch, and no second agent has run or read it; under root 154 the completions of a closed node were sampled and searched, not listed, because no closed node has fewer than 5 free directions, and that none of them is a leaf rests on Lemma~\ref{lem:C:L4}, on the hypothesis of Lemma~\ref{lem:C:direct} on $\underline\omega$ and on the check of the number of the test at every node; the number $\underline\omega$ is an input of the branch and was compared with the exact $\omega_5$ on the examined completions only; above 16 blocks the branch was tested at nodes with 17 to 20 blocks and 5 to 7 free directions only, under one root, and complete partitions below a node of the branch only at 11 to 16 blocks; the values that were checked are those that the patch wrote out, and that the binaries of the runs computed the same is supported by equal counters and leaves, not shown line by line.
```

### 16. `aC-search.tex`: provenance of Section C.6 (line 790 after both patches)

Names the source of the new paragraph. The last sentence is a statement about my own comparison (list 3, item 1).

Old:

```latex
Version 2 of the report was not in the folder when this was written.
\end{provenance}
```

New:

```latex
Version 2 of the report was not in the folder when this was written. The paragraph on the test of step (D4) and the additions under [GAP 1] follow \file{structure/direct-branch-test.md}, version 1 (18 November 2026), Sections 0 to 7; sizes and hashes are in Table~\ref{tab:C:sources}. For this paper a helper of its writer compared the numbers quoted from that report with the logs in \file{structure/direct-branch-test.zip} (\file{logs_job_logs.txt}, \file{logs_job_comp2.txt}, \file{logs_job_comp_first_start.txt}, \file{logs_cmp_dumps.txt}, \file{logs_cmp_dnopen.txt}, \file{logs_cmp_versions.txt}, \file{logs_job_penmaxm_a.txt}, \file{logs_job_pm10dump_922.txt}, \file{logs_job_pm10dump4_922.txt} and \file{logs_margins_by_F.txt}) and found no difference; this compares the report with its own logs and is not a repetition of the test.
\end{provenance}
```

### 17. `aC-search.tex`: Section C.7, "The versions of the program", item "Version 3"

Source: `solvers/integer-ranges.md`, version 1, Section 3: "Gamma may be any fraction between 224 and 294.7 with denominator up to 4,096 (line 652 of version 3); the largest 128-bit expression then has 116 bits at the guard [X]; the runs of C2 use 224". Item 5 of list 3 of patch-P2.

Old:

```latex
the tests of Step 5 are made in another order, and before the second part of (H3) the penalty bound is tried again with up to 32 rounds.
```

New:

```latex
the tests of Step 5 are made in another order, and before the second part of (H3) the penalty bound is tried again with up to 32 rounds. Version 3 accepts as $\Gamma$ any fraction between 224 and 294.7 with a denominator up to 4096 (line 652 of its source), and not only the four values of Section~\ref{sec:C:alg}; the run of this paper that was made with it has $\Gamma=224$ (read from the code by the author of the program, \file{solvers/integer-ranges.md}, version 1, Section 3; by the same section the largest 128-bit expression then has 116 bits at the stops of the program).
```

### 18. `aC-search.tex`: Table `tab:C:sources`, group "Reports of the verifying agents"

Three rows: the report of the test, its archive, and Verifier 2's check of stage 2. Sizes and sha256 recomputed from the shared folder on 19 November 2026, 00:01 UTC.

Old:

```latex
\multicolumn{3}{@{}l}{\emph{Reports of the verifying agents}}\\
```

New:

```latex
\multicolumn{3}{@{}l}{\emph{Reports of the verifying agents}}\\
\path{structure/direct-branch-test.md} (version 1)&31{,}142&\texttt{61917f759be87da2f0124930dca7b930\allowbreak 55a0624dabf01ccccfa764533aade0d1}\\
\path{structure/direct-branch-test.zip} (programs, logs and dumps of that test)&790{,}546&\texttt{8b4854e6260e04fd0ff8c9899d7d6ae0\allowbreak 62291bb67c2dfce1f35f2bc1bba1f230}\\
\path{verification2/paper-stage2-check.md} (version 1)&31{,}131&\texttt{5f08fda3e7db1a92317bc47f72fa5ffb\allowbreak b977aa5af9ae9d878e30287f2c7a4a55}\\
```

### 19. `checks/aJ-tpl-2.tex`: table of the files of Claim C5 (Appendix J), group "Readings and tests of the program"

One row; the generator fills in size and sha256.

Old:

```latex
F verification2/g13-check-logs.zip | logs of Verifier 2's check of rule G13
```

New:

```latex
F verification2/g13-check-logs.zip | logs of Verifier 2's check of rule G13
F structure/direct-branch-test.zip | programs, logs and dumps of the structure agent's test of the branch for nodes with more than 16 blocks
```

### 20. `checks/aJ-tpl-2.tex`: Claim C5 (Appendix J), paragraph "The run in numbers"

Source: `structure/direct-branch-test.md`, version 1, Sections 0 and 3. Kept short (Appendix J is close to its size limit); the details are in Appendix C.

Old:

```latex
199{,}743 nodes closed; 40{,}202 direct-mode nodes with more than 16 blocks, all under one root.
```

New:

```latex
199{,}743 nodes closed; 40{,}202 direct-mode nodes with more than 16 blocks, all under one root (root 154 of shard 26). The branch of the program for these nodes was tested by the structure agent on 18 November 2026 on every one of them, in run K and in run J, with programs of its own: 0 differences in the sum, in the decision to close the node and in the children (\path{structure/direct-branch-test.md}, version 1). This is a test by a second program of the agent that had read the branch, not by a second agent; the test and its limits are in Appendix~\ref{app:C}, Section~\ref{sec:C:evidence}.
```

### 21. `checks/aJ-tpl-2.tex`: Claim C7 (Appendix J), paragraph "The run in numbers"

A pointer only.

Old:

```latex
193{,}530 nodes closed; 40{,}202 direct-mode nodes with more than 16 blocks, all under one root.
```

New:

```latex
193{,}530 nodes closed; 40{,}202 direct-mode nodes with more than 16 blocks, all under one root (root 154 of shard 26; for the test of the branch on these nodes see Section~\ref{sec:J:C5} and Appendix~\ref{app:C}, Section~\ref{sec:C:evidence}).
```

## 2. Places that the task names and that the patch leaves as they are

1. `aC-search.tex`, the paragraphs "Results" of run K and of run J (lines 844 and 862 after both patches): they say that the 40,202 nodes "were treated by step (D4), all of them under root 154 ([GAP 1])". They do not speak of a test, and [GAP 1] now reports it. Not changed.
2. `aC-search.tex`: there is no remark on step (D4) of its own. Remark `rem:C:variants` names (D4) only for version 3 ("if in (D4) the node is branched without a test"); it is a statement about the algorithm and stays.
3. `s9-status.tex`, Section 9.7, paragraph "Where an error would most likely hide", item 1: it does not name the branch ("some of its rules were tested against independent enumerations only at small nodes"). Not changed. The author may want to add that for step (D4) the test now reaches the nodes of the runs; I did not, because the item is the author's judgement.
4. `checks/aJ-tpl-2.tex`, the two paragraphs "The run in numbers": they did not say that the branch was not tested. I added one short pointer in each (changes 20 and 21), because they are the only places of Appendix J that name the 40,202 nodes without a pointer; delete them if Appendix J must not grow at all (887 bytes with the table row of change 19).
5. `checks/aJ-tpl-2.tex`, line 75 (written by patch-P2): "in direct mode at most 16 with the penalty bound and at most 30 without it (a stop of the program), 20 seen at the 40{,}202 nodes of root 154". The test agrees (17 to 20 blocks). Not changed.

## 3. Statements of the patch that are not taken from the text of the report named at the place

1. **Change 16, last sentence** (provenance of Section C.6): "a helper of its writer compared the numbers quoted from that report with the logs in `structure/direct-branch-test.zip` ... and found no difference". This is my own comparison (the ten log files named there, and `sha256sum -c SHA256SUMS.txt`: 59 of 59 members). It repeats nothing of the test. Delete the sentence if the paper should cite the report only.
2. **Change 11, item (8), sentence in parentheses**: that the 40,202 nodes of each copy of each run are at root 154, measured from the logs of all jobs, is from `solvers/integer-ranges.md`, version 1, Section 2.4 ("40,202 nodes per copy are of that kind, all at root 154 [M]") and the table of Section 3, not from the test report. In the output `run_maxima.out` of that report the largest `dnopen` of one root is 40,202 (root 154) and the sum of `directNodesWithoutPenaltyBound` is 40,202, for both copies of run K and of run J. The test report itself says that it saw this for run K in shard 26 only (limit 8), and the patch says so in Sections 7 and 9 and in Appendix C.
3. **The translation of the report's terms** is mine: the "L4 number" $B(N)=3360+\frac{1680}{31}(\Phi_5(N)+F)-\frac{141}{62}\lambda$ of the report is the left side of the test of step (D4) of Appendix C (with $\Phi_5=2\cdot2^{-k}\sum_z\max_xg_z$ and $\kappa=\frac{141}{62}$ for $\Gamma=\frac{589}2$; I checked the algebra); $\lambda$ is $\underline\omega$; the properties (C) and (E) of the report are what the proof of Lemma `lem:C:direct` uses for (D4); "closed by a pattern rule" is "closed by rule (TB)"; the field `nodes` of a root line counts pair-root nodes (as in patch-P2).
4. **Change 11, "its sha256 is the one of Section C.7"**: I compared the hash of the binary R3 of the report (140f17f5…9bf0) with the hash of the binary of run K in `aC-search.tex`: equal. The paper gives no hash of the binary of version 7; the report says that the binary R1 (cadf846e…8c01) has the hash that `solvers/paper-engine.md` gives, and line 269 of that document has it. The patch does not print the hash of version 7.
5. **Change 15, the sentence "So what Assumption C.. says about (D4) was compared with a second program at every node at which the runs used the branch"** is my summary of parts (i) and (ii) of the report, not a quotation. The words of the report are: "In every comparison the engine and my programs agree". Limit 10 (the dumps are what the patch sees) is stated in the next sentence. Delete the summary sentence if it is felt to say more than the report.
6. **Changes 3 and 14, "Until 18 November 2026 it had not been tested" and "Before 18 November 2026 no test of a verifying agent exercised the branch"**: from the first paragraph of the report ("At the time of that reading no published run had entered it, and it had not been tested by a second agent") and the earlier text of the paper. The rerun of root 154 by the author of the engine with its instrumented copy (patch-P2) was made on 18 November as well; the text keeps calling it a rerun, not a test.
7. **Entry 21 of the list of errata** (change 13): I cite it by its number only. I could not see the entry as the author has updated it: the copy in `/tmp/paper-base` and the published `paper/source-errata.md` (sha256 a9b4e2b1…eb42 when I read it) still say "has not been tested by a second agent; a test ... was running at the time of this list (`structure/direct-branch-test.md`, not yet in the folder)".
8. **Change 8 (Verifier 2)**: "by the argument of the paragraph 'Exact arithmetic' (a value that is at most $f_4$ is at most $c_0$)" is my identification of Verifier 2's argument ("the value of a partition of level 4 with k ≤ 30 blocks is 448N/2^30 with an integer N; if h ≤ f, then N ≤ FloorCap") with the argument that the paragraph already prints. "nor whether a log of a run shows a failed assertion" renders its words "whether a log of a run shows the abort (none is reported)".
9. **Change 17 (version 3 and Γ)**: from `solvers/integer-ranges.md`, Section 3, an audit by the author of the program; the text says "read from the code by the author of the program". I looked at line 652 of version 3 myself and it reads as the report says (`GAMD > 4096 || GAMN < 224 * GAMD || GAMN * 10 > 2947 * GAMD`); the patch does not claim this reading. Change 4 says "the program accepts ... only; its version 3 accepts more values": "the program" is version 7.3, by the convention of Section C.7. For version 7 the same follows from the report (its comparison of the texts); for version 5 I saw the same test in line 882 of its source, which the patch does not state.
10. **Not explained by the report:** the root line of root 154 has 64 fields that are not times, the root line of root 922 has 63 (both numbers are in the report and in its logs). The patch gives both numbers as the report does.
11. **Stored records that lack something** (the report says so itself, Section 8): the dump of root 922 at the limit 10 (87.5 MB) is not in the archive, and neither are the engine binaries with the dump patch; the two dumps of root 154 and the logs of all jobs are. The run of the first job for the exact $\omega_5$ on all 40,072 completions of run J was stopped by the structure agent and replaced by the sample of 4,000 (report, Section 4.3); the patch quotes the 4,000.

## 4. Contradictions and places where two texts differ

1. **`s7-claims.tex`, Claim C7, "Not covered" (text of the base, kept by patch-P2):** "the branch for nodes with more than 16 blocks, as in Claim C5 (the same 40{,}202 nodes in each copy)". Read as "the same nodes as in run K" this is wrong by the report, Section 3: "The two runs do not visit the same 40,202 nodes: 29,998 nodes occur in both runs, 10,204 only in run J and 10,204 only in run K." Change 2 rewords it. (Within one run the two copies are equal in the count and in the 64 fields of the root line; the report compared the nodes of one patched run per run, not the two copies node by node.)
2. **`paper/source-errata.md`, entry 21, as published and as in `/tmp/paper-base`:** "has not been tested by a second agent; a test on root 154 by the structure agent was ordered ... and was running at the time of this list (`structure/direct-branch-test.md`, not yet in the folder)". The report is in the folder since 18 November, 23:40 UTC. By the task the author has updated the entry; I did not edit the source of the list. A wording that agrees with the patch: "tested by the structure agent on 18 Nov on all 40,202 nodes of each run with programs of its own (`structure/direct-branch-test.md`, version 1: nothing found); a test by a second program of the agent that had read the branch, not by a second agent".
3. **`structure/verification-solvers.md`, Section 6.2** ("None occurs in the published runs") against the report, first paragraph ("At the time of that reading no published run had entered it"): the two agree; the sentence is out of date for runs J and K, which is what entry 21 says.
4. **`solvers/paper-engine.md`, Section 11, observation A** (quoted in [GAP 1]: "I know of no test by another agent aimed at it") is out of date since the report. [GAP 1] keeps the quotation as a statement of that day and reports the test after it.
5. **Check (A1), Step 10, against place S1** (already in list 5 of patch-P2, item 1): "every root with index ≡ i modulo n has a root line in shard i" describes the check; the script takes the roots from the header. Changes 6 and 9 now say so in Step 10 and in Remark `rem:C:accept`. The statement of the remark was "Check (A1) reads them off the logs"; it is now "with one precision for the program".
6. **Section C.4, "the program accepts Γ ∈ {224, 832/3, 290, 589/2} only", against version 3** (`solvers/integer-ranges.md`, Section 3: "Gamma may be any fraction between 224 and 294.7 with denominator up to 4,096"): changes 4, 7 and 17. No proof uses that Γ is one of the four values.
7. **No contradiction found** between the report and the numbers of the paper on the branch: 40,202 nodes per copy, root 154, the count 0 elsewhere in run J, at most 20 blocks at these nodes (the rerun of the author of the engine, patch-P2: "at most 20 blocks"; the report: 17 to 20), the binaries and lists of the runs (hashes equal to those of Section C.7 where the paper prints them), the thresholds $\frac{2342783}{496}$ and $\frac{18739679}{3968}$, and the condition "or more than 8 free directions" in the entry of the branch (provenance of Section C.4).
8. **No contradiction** between Verifier 2's Section 5 and the report of the author of the program (Section 9.1): both name line 1078 for the integer and line 1326 for the test in version 7.3, and lines 1028 and 1273 in version 7. Verifier 2 adds line 408 (function `exceeds`). The two margins 204.62 and 194.81 stay statements of the author of the program (computed before the runs) with its measurement from the logs (204.6 and 194.8).

## 5. Left to the author (not in my files, or not asked)

1. `checks/paper_sources.txt`: rows to add, so that the table of the internal documents of Appendix J lists the new sources (Table `tab:C:sources` of Appendix C has them after change 18):
   - `61917f759be87da2f0124930dca7b93055a0624dabf01ccccfa764533aade0d1 31142 structure/direct-branch-test.md`
   - `5f08fda3e7db1a92317bc47f72fa5ffbb977aa5af9ae9d878e30287f2c7a4a55 31131 verification2/paper-stage2-check.md`
   - and, from patch-P2, `c8f0231cee7da3c3c9a115d71645fcdc002ce2dcbd80b2aa02b2245c6c03f8c3 48931 solvers/integer-ranges.md`.
2. `s10-repro.tex`, line 5 (the number of files and bytes of the manifest): 708 lines after both patches in my test; it moves with the folder.
3. `checks/source-errata.src.md`: entry 21 (see list 4, item 2); row 35, cell "confirmed by": Verifier 2's Section 5 can be added beside Section 9.1 of the report of the author of the program (proposed in patch-P2-changes.md, Section 2).
4. Section 9.6 of `s9-status.tex` (line 99, "was asked to confirm"): unchanged, as ordered.
5. Items 6 and 7 of list 3 of patch-P2 (`aB-inputs.tex`, lines 111, 115, 455 and 580) were not ordered in this follow-up and are not made.
6. `s9-status.tex`, Section 9.7, item 1 (list 2, item 3 above).
