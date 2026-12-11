# Audit of the claim $V_2\le17/48$ (repository `yangsong97/levine-hat-bounds`, commit `22a8342`)

Author: literature agent. 2026-11-11 to 2026-11-12. **Status: COMPLETE.**

Claim audited ("Theorem 2" of the repository): $\max_PH_5(P)\le4760/13440=17/48\approx0.354167$ for the affine hint
of dimension 5 (32 rows, 62 columns), hence $V_2\le17/48$.

## Verdict

**The claim holds up under everything I could check: $V_2\le17/48$ is verified by proof audit, complete code
reading, complete rerun and independent reproduction of all inputs of the $d=5$ search. The $d=5$ search itself
is the authors' program; it was rerun, not re-implemented.** No error of any kind was found.

| | What | Result |
|---|---|---|
| **Proven** (by hand, written out here or in the files named) | $V_2\le\max_PH_d(P)$; hyperplane and frame averaging; every pruning inequality of the $d=5$ search (root cap, frame bound, envelope, level cap, partial-exact cap, coupled bound, direct bound); the three symmetry reductions (root normalisation, 32-element kernel rule, lex-leader) and their compatibility | all correct (Sections 2, 3; `baseline-reproduction.md`; `summary.md`) |
| **Read** | `src/bb5Z.cpp` completely (767 lines), every line of its diff to `src/bb5V.cpp` (334 lines), `orbit4.cpp`, `expand4.cpp`, the checking and merging scripts | no soundness error found (Section 4) |
| **Rerun** | the complete $d=5$ search with the repository's `bb5V` on the repository's 57 task ranges, on three machines | **complete and identical**: 57 of 57 chunks, 71,462,105,356 nodes, one surviving partition, 0 violations; all counters equal to the published logs; for the 37 chunks the authors ran with the same engine the logs are identical line by line (Section 5.2) |
| **Independently reproduced** (my own code, exact arithmetic) | the $d=3$ table (all 190,899,322 scores, byte-identical); $\max H_4=57/160$; the complete list of $d=4$ partitions above $4760/13440$ (291 orbits, 23,848,160 labelled partitions) by a different pruning method; the binary level lists read by the engine (identical as a set); the envelope (sound as used, equal at every point that can matter); 6,624 values of the three new bounds at 207 search nodes; the value of the surviving partition, $44747/126976<17/48$ | all agree (Sections 5.1, 5.4) |
| **Tested** | path replay (6,270 node checks on 190 known partitions, both engines); planted solution (the engine finds 308 partitions of the best known value when the threshold is set just below it) | 0 violations; passed (Sections 5.3, 5.4) |
| **Not done** | an independent implementation of the $d=5$ search; a rerun without the lex-leader rule; a complete brute-force enumeration at $d=4$ with the repository's own method down to floor 4756 (stopped at 6% of its tasks, results consistent); reading of the earlier engines, of `bb4*.cpp` and of the annealing programs | see Section 7 |

Suggested status for the leaderboard: **"$V_2\le17/48$: verified by us (proofs, full code reading, full rerun,
inputs reproduced independently); $d=5$ search not independently re-implemented."**
## 1. Structure of the proof

Units: all values of $H_4$ and $H_5$ in multiples of $1/13440$; $\tau=4760$.

1. Every partition $P$ of the 62 labels has a hyperplane $T$ of the coefficient space with the largest $H_4(P|_T)$. If that is $\le\tau$, the hyperplane average gives $H_5(P)\le\tau$.
2. Otherwise a symmetry moves $T$ to $T_{16}=\{a<16\}$ and $P|_{T_{16}}$ to the representative $R$ of its $G_4$-orbit; $H_4(R)>\tau$, so $R$ is one of the 291 roots, provided the root list contains **every** orbit with $H_4>\tau$.
3. Below each root the 32 labels with $a\ge16$ are placed in increasing order. A node is discarded only if (i) a completed hyperplane beats the root, (ii) a valid upper bound for $31H_5$ over all completions is $\le31\tau$, or (iii) a symmetry breaking rule applies.
4. Complete partitions that are not discarded are scored exactly. One exists; its value is below $\tau$.

So the claim rests on: the inequalities in 3(ii); the symmetry rules in 2 and 3(iii); the $d=4$ data (root list, level lists, envelope); correct implementation; complete coverage of the search tree by the runs.

## 2. The bounds used for pruning, with proofs

Notation: $c(x)$ number of kept labels covering $x\in\mathbb F_2^5$; $c_T(x)$ the same for labels with $a\in T$. Every $a\ne0$ lies in 15 of the 31 hyperplanes, so $\sum_Tc_T=15c$ and
$$15\cdot62\,H_5(P)=\mathbb E\max_x\sum_Tc_T(x)\le\sum_T\mathbb E\max_xc_T(x)=\sum_T30\,H_4(P|_T).\tag{A}$$
A node is a placement of the labels $0,\dots,i$; blocks of placed labels never merge later, so the joint law of the retention of placed labels is final.

**Caps on a single hyperplane** $T\ne T_{16}$ (each is an upper bound for $H_4(P|_T)$ for every completion):
- *Root value* $h_0$: by the normalisation in step 2.
- *Frame bound*: $H_4(P|_T)\le\frac1{15}\sum_{W\subset T}F_W$, and each $F_W$ is at most the maximum of the $d=3$ table over the completions of its current prefix. (Averaging over the 15 frames of $T$; prefix maxima are monotone.)
- *Envelope*: let $s$ be $256\cdot$(frame loss forced so far) $=15\cdot82944-$(sum of the 15 frame bounds). The final frame loss is at least $s$, and $g^*(s)=\max\{H_4(Q):\text{frame loss of }Q\ge s\}$ is non-increasing, so $H_4(P|_T)\le g^*(s)$. Needs: for each exact loss value below $L=104$ the largest $H_4$ over **all** $d=4$ partitions with that loss; for loss $\ge104$ the frame bound $4860-104$.
- *Level cap*: the hyperplane is carried to the standard $d=4$ labels by a linear isomorphism under which its labels arrive in the standard order (checked by assertions in the program). If the final $P|_T$ has $H_4>4760$ it is in the list of all such labelled partitions and extends the current prefix, so $H_4(P|_T)\le\max(4760,\ \text{largest value among list entries extending the prefix})$. Needs: the list is complete.
- *Partial-exact cap*: $30H_4(P|_T)=\mathbb E\max_xc_T\le\mathbb E\max_xc_T^{\rm placed}+\tfrac34p_2+\tfrac12p_1$, with $p_2$ the number of $a\in T$ with both labels unplaced and $p_1$ the number with only $(a,1)$ unplaced. Proof: pointwise in the retention state, $\max_x(u+v)\le\max_xu+\max_xv$; one unplaced label contributes at most $\mathbf 1[\text{its block is kept}]$ at every point, expectation $\tfrac12$ whatever block it joins; a pair $(a,0),(a,1)$ covers every point exactly once, so it contributes at most $\mathbf 1[\text{one of the two blocks is kept}]$, expectation $\le\tfrac34$.
- *Exact value* once all 30 labels of $T$ are placed.

**Coupled bound.** For a set $A$ of hyperplanes and $G=A\cup\{T_{16}\}$:
$$\mathbb E\max_x\sum_Tc_T\le\mathbb E\max_x\sum_{T\in G}c_T+\sum_{T\notin G}\mathbb E\max_xc_T,\qquad
\mathbb E\max_x\sum_{T\in G}c_T\le\mathbb E\max_x\sum_{T\in G}c_T^{\rm placed}+\sum_{T\in A}\big(\tfrac34p_2(T)+\tfrac12p_1(T)\big).$$
The first is subadditivity of the maximum. The second is the residual argument with weights: an unplaced pair with $a$ in $w$ hyperplanes of $A$ contributes at most $w\cdot\mathbf 1[\text{one of its blocks is kept}]$. Any choice of $A$ gives a valid bound, and a bound computed at an ancestor node stays valid at its descendants, because it holds for every completion of the ancestor.

**Direct bound.** $62H_5=\mathbb E\max_xc\le\mathbb E\max_xc^{\rm placed}+\tfrac34p_2+\tfrac12p_1$ over all labels. Same proof.

**Prune rule.** $S=h_0+\sum_{T\ne T_{16}}\mathrm{cap}_T\le31\tau$, or (coupled value)$/30+\sum_{T\notin G}\mathrm{cap}_T\le31\tau$, or direct bound $\le62\tau$; each implies $H_5\le\tau$ for every completion by (A).

## 3. Symmetry reductions, with proofs

Let $\Gamma_R$ be the group of elements of $G_5$ that map $T_{16}$ to itself and the root partition $R$ to itself (as a partition). Its elements are the lifts $(a,b)\mapsto(Ma,b\oplus a\cdot c\oplus s)$ with $M|_{T_{16}}$, $c|_{T_{16}}$, $s$ a stabiliser of $R$ in $G_4$, $M(16)=16\oplus\mu$ ($\mu\in T_{16}\cup\{0\}$) and the 16-component of $c$ free: 32 lifts per stabiliser element. The 32 lifts of the identity form the kernel $K$; it fixes every root label and acts regularly on the 32 outside labels.

- *Root normalisation.* $G_5$ is transitive on hyperplanes and the stabiliser of $T_{16}$ induces all of $G_4$ on its labels; $H_5$ and the multiset of hyperplane values are invariant. So every $P$ whose best hyperplane exceeds $\tau$ has an image extending a root in which no hyperplane beats the root.
- The set of extensions of $R$ in which no hyperplane beats the root is invariant under $\Gamma_R$. Write an extension as the word $(c_{30},\dots,c_{61})$ of block names, root blocks named $0..K_0-1$ and new blocks numbered by first appearance. In every $\Gamma_R$-orbit keep the lexicographically smallest word.
- *Lex-leader test* (program: up to depth 12): a prefix is discarded if some $g\in\Gamma_R$ maps it to a word that is smaller at the first position where they differ, all earlier positions of the image being determined by the prefix. The smallest word of an orbit is never discarded: the image of a full word under $g$ would be smaller.
- *Kernel rule* (program: all depths): every outside label must have type $\ge$ the type of label 30, where type $=$ root block index, or $K_0$ for a new block. The smallest word of an orbit satisfies it: if some label $j$ had a smaller type, its block is a root block with a smaller name than $c_{30}$; the kernel element sending $j$ to label 30 fixes the names of root blocks and gives a word that is smaller at position 30.
- Hence both rules together keep the smallest word of every orbit: **they are compatible**. (This is the point where two symmetry-breaking rules can go wrong; here they do not, because the kernel is a subgroup of $\Gamma_R$ and both rules are consequences of minimality in the same order.)

## 4. Reading of the source

Files as in the snapshot `yangsong97-levine-hat-bounds-22a8342.zip`. I read `src/bb5Z.cpp` completely and every line of `diff src/bb5Z.cpp src/bb5V.cpp`, plus `orbit4.cpp`, `expand4.cpp`, `check_d5.py`, `merge_chunks.py`, `run_d5v.sh`, `verify_bounds.py`. I did not read `bb4y.cpp` beyond its envelope output; its results are replaced by my own lists (Section 5.1).

Points checked:
- Units. $U=1/(2^{25}\cdot105)$; `exactH4U` returns $7\cdot2^{24-K}M$ with $M=\sum_S\max_xc_S$; $\tau$ is `tauM<<18`; frame sums are multiplied by 1024; residuals $\tfrac34\cdot7\cdot2^{24}=88080384$, $\tfrac12\cdot7\cdot2^{24}=58720256$; direct bound uses $105\cdot2^{24}$ and residuals $1321205760$, $880803840$. All consistent.
- Evaluator `evalM`: Gray code over the outer blocks, table of the inner $\le16$ subsets, minimum of `BASE - count`; no overflow (weighted counts are at most $31\cdot15=465<1000$). Self-tested at start-up against a second implementation.
- Geometry. The 140 non-root frames and 30 non-root hyperplanes are built with assertions that (a) the cover vectors agree with the canonical $d=3$ / $d=4$ labels under the chosen linear maps, (b) outside labels reach each frame and hyperplane in canonical order. 16 representative points per hyperplane are the points with the lowest set bit of the normal equal to 0; correct because $a\cdot(x\oplus n)=a\cdot x$ for $a\in T_n$.
- Caps (`recomputeS`): minimum of the six caps of Section 2; the envelope index is $15\cdot82944-$frame sum; level cap by binary search of the prefix interval in the sorted key list plus a range minimum. A hyperplane with more than 16 blocks is put at the floor, correct because no list entry has more than 16 blocks.
- `peCap`, `coupledA`, `directS`: exactly the three bounds of Section 2; weights in `coupledA` are (1 for a root label) + (number of hyperplanes of $A$ containing the label).
- `push`/`pop`: every quantity that enters a bound is saved and restored (frame states, frame sums, level keys, caps, group mask and value, block count). The only field not restored is a scratch copy of the best bound, which is recomputed before use.
- Kernel rule and `lexPrune`: as in Section 3. The list of symmetry elements is built from all stabiliser elements of the root and all 32 lifts.
- `bb5V` additions: (1) pair tables give the partial-exact cap of every child and grandchild from one evaluation; I checked the six case formulas by hand (they follow from $\max(m_0+1,m_1)=\max(m_0,m_1)+[m_0\ge m_1]$), and the program tests them against direct evaluation at every start (34,798 placements, 0 mismatches in every log). (2) A child is discarded before it is built if (parent caps lowered by the table values) already give a total $\le31\tau$; sound because no cap can increase from parent to child. (3) A filter skips candidates in the greedy choice of $A$; affects speed only.
- Chunking: tasks are generated deterministically; `check_d5.py` checks contiguous coverage and equal settings. It does not check that all chunks used the same input files; the logs show the same list size, level values, floor and symmetry counts in each chunk.

Observations that are not errors:
- The proof needs 8 GB only for the tables; nothing depends on floating point (floating point appears only in printed diagnostics).
- Chunks 0–12,749 were run by the authors with `bb5Z`, the others with `bb5V`. The rerun uses `bb5V` for all chunks; the node counts agree in every chunk (Section 5.2), so the two engines visit the same tree there.

## 5. Reruns and recomputations

### 5.1 The $d=4$ inputs of the $d=5$ search

The $d=5$ search reads three things from the $d=4$ stage: the root list (291 orbits), the level lists (all
23,848,160 labelled partitions with $H_4>4760/13440$, built from the root list by `expand4`), and the envelope.
Their soundness condition is completeness: no further $d=4$ partition with $H_4>4760/13440$ exists, and the
envelope function $g^*(s)$ used by the engine is at least $H_4(Q)$ for every $d=4$ partition $Q$ with frame loss
$\ge s$. What was confirmed, by which method:

**(a) Root list: reproduced by a different method.** My program `d4list` (`literature/d4-lists.md`: the frame
bound plus a pruning rule derived from the refined hyperplane average; proofs there, checked by the structure
agent; own code) enumerates all $d=4$ partitions above a floor. At floor 4756 ($L=104$): 1,822,556,815 nodes,
1,272,951 complete partitions reached, 9,160 written with $H_4>4760/13440$, which reduce to **291 orbits with
23,848,160 labelled partitions: the same representatives, orbit sizes and values as the repository's
`orb_S104.txt`**; per level (units 1/13440): 4788: 11, 4781: 48, 4774: 57, 4770.5: 15, 4768.75: 13, 4767.875: 11,
4767: 69, 4765.25: 34, 4763.5: 33. My runs at floors 4750 and 4740 contain the same 291 orbits. The orbit
reduction was done with three programs of mine (orbit expansion, canonical forms over all 645,120 group
elements, staged canonical forms) with byte-identical results. In addition the solvers agent's enumerator (its
own code and pruning) agrees with my lists at floors 4750 and 4740 on all pair-free orbits (comparison by the
orchestrator), and all 291 orbits above 4760 are pair-free.

**(b) Level lists: identical as a set.** `check_lists_bin.cpp` generates all labelled images of my 291 orbits
with my own code and compares them with the keys of `data/lists_F4760.bin` (written by the repository's
`expand4`, the file the engine reads): 23,848,160 on both sides, no duplicates, identical sets. The kit of the
rerun checks the SHA-256 of this file on every machine before the search starts.

**(c) Envelope: sound as used, equal wherever it can matter.** The engine uses
$g^*(s)=\max\big(4756,\ \max\{\mathrm{env}[r]:s\le r<104\}\big)$ with `results/d4/S104/merged_env.txt` (285 loss values
below 104). The step function is $g^*=4788$ up to loss 40, 4781 up to 42, 4774 up to 48, 4765.25 up to 49, 4763.5
up to 50, 4760 up to 76, then 4756.

- Soundness (`check_envelope.py`, my complete list above 4750, each written partition with its exact frame sum):
  $g^*(\mathrm{loss}(Q))\ge H_4(Q)$ for all 105,557 listed partitions, 0 violations. Every partition not on the list
  has $13440H_4\le4750<4756\le g^*$. Hence $g^*$ is a valid cap.
- Equality: at all 43 loss values where the repository's envelope value exceeds 4750 it equals the largest value
  in my list, and neither side has a loss value the other lacks. At all 103 loss values below 72 it equals the
  envelope of my complete brute-force run at $L=72$ (`baseline-reproduction.md`), whatever the value.
- **Not reproduced:** the 181 envelope points with loss in $[72,104)$ and value $\le4750$. They cannot affect the
  search: the engine takes the maximum with 4756, so an envelope entry at or below 4756 is never used.

**(d) Brute force with the repository's own method (frame bound only, my code `d4bb -kernel`): not completed.**
Complete at $L=72$. At $L=104$ (358 roots, 43,072 tasks, about $7\cdot10^{11}$ nodes without a lex-leader rule) the
run was stopped on the orchestrator's decision after 2 h 16 min at task 2,746 of 43,072, when (a) to (c) had made
it redundant. The 9,089 partitions it had written are all in the list of (a) and reduce to the same 291 orbits.

### 5.2 Complete rerun of the $d=5$ search

Set-up: the repository's `bb5V`, built with its Makefile (`g++` 13.3, `-O3 -march=native`); `data/Ntab.bin`,
`data/PM.bin` from `local3b`, `data/lists_F4760.bin` from `expand4` on `results/orbits/orb_S104.txt`; threshold
4760; the same 57 task ranges as the repository's logs. Three machines of the same kind (4 threads, AVX-512):
A (mine) for tasks $[0,15150)$, helpers B and C for $[15150,26350)$ and $[26350,43500)$, set up from
`literature/rerun-d5-kit.zip` (SHA-256 of six source and input files and of the three regenerated tables, smoke
test with a known node count).

| Machine | chunks | nodes | chunk time | result |
|---|---|---|---|---|
| A | 24 (23 ranges of $[0,15150)$ and 16150:16350 as a timing test) | 9,302,115,297 | 103.7 min | identical to the repository's logs |
| B | 17 | 27,302,974,807 | 58.3 min | identical |
| C | 17 | 34,915,933,854 | 69.0 min | identical |
| union (16150:16350 counted once) | **57 of 57** | **71,462,105,356** | | **COMPLETE AND IDENTICAL** |

`compare_rerun.py` (in the kit) on the union: for each of the 57 chunks the rerun log agrees with the
repository's in node count, number of lex-leader prunes, number of leaves, tau, number of roots (291), task
total (43,500), lex-leader depth (12), total number of symmetry elements (196,189), size of the level lists
(23,848,160), bound settings and surviving partition; violations and consistency failures are 0 and all
self-tests report 0 mismatches. The repository ran the first 20 chunks (1,976,446,062 nodes) with the older
engine `bb5Z`; there only these fields are comparable, and they agree, so the two engines visit the same tree on
those chunks. For the 37 chunks the repository ran with `bb5V` the complete logs are identical line by line apart
from wall-clock lines (every counter, the depth profile, the histogram of exact hyperplane values). The sum of
the repository's node counts is the same number, 71,462,105,356.

The repository's `scripts/check_d5.py` on the merged directory of the 57 rerun logs: contiguous cover of
$[0,43500)$, same settings in all chunks, no violation, "PROVED (1 surviving partitions, all scored exactly; best
H5 = 0.352405179 <= tau)". The envelope line, the level-list line and the symmetry line are the same in all 57
logs.

The surviving partition (chunk 6350:7150, 17 blocks) was re-scored with my own evaluator
(`rescore_survivor.py`): $H_5=44747/126976\approx0.352405$ ($4736.33/13440$), below $17/48$ by $671/380928$. It
survives because its hyperplane average is $4760.47/13440$ (28 of its 31 hyperplane restrictions exceed 4760,
the largest is 4781).

### 5.3 Planted-solution test

Purpose: check on a known answer that pruning and symmetry breaking together do not lose a partition above the
threshold. `bb5V` was started with threshold $\tau=4745/13440$, just below the best known value
$1401/3968=4745.32/13440$, from the single root that is the orbit (line 8 of `orb_S104.txt`) of a best
hyperplane of the repository's 8-block partition. In 40 minutes it returned 308 distinct complete partitions as
leaves; all 308 have $H_5=1401/3968$ exactly by my own evaluator (240 with 6 blocks, 33 with 7, 35 with 8). The
run was then stopped; it is a test, not a complete search at that threshold.

### 5.4 Bound routines, path replay, survivor

- `my_verify_bounds.py` (my own exact-fraction recomputation of the partial-exact caps, the coupled bound and
  the direct bound from their definitions): the authors' two stored dumps (86 nodes each, engines `bb5V` and
  `bb5Z`) and a fresh dump from my machine (35 nodes): 207 nodes, 6,624 values, 0 mismatches.
- Path replay (the authors' test, run on my machine with both engines on `paths.txt`, `paths_lift.txt`,
  `paths3.txt`): 190 partitions, 6,270 node checks, 0 bound below the truth, identical checksums for the two
  engines.

## 6. What I ran and what I only read

- Ran (repository's programs): `local3b`, `expand4`, `bb5V` on 24 of the 57 task ranges (the other 33 on two
  helper machines, same kit), `bb5V` and `bb5Z` in path-replay mode, `bb5V` with `CHKDUMP`, `bb5V` at
  $\tau=4745$ (planted test), `check_d5.py` on the repository's logs and on the rerun logs.
- Ran (my own programs): `d3table`, `d3orbits`, `d3canon`, `d4bb`, `d4list`, `d4orbits`, `d4canon`, `d4canon2`,
  `check_exact.py`, `check_lists_bin`, `check_envelope.py`, `my_verify_bounds.py`, `check_survivor.py`,
  `rescore_survivor.py`, `check_plant.py`, `chunk_summary.py`, `compare_rerun.py`.
- Only read: `bb5Z.cpp`, the `bb5V` diff, `orbit4.cpp`, `expand4.cpp`, `check_d5.py`, `merge_chunks.py`,
  `run_d5v.sh`, `verify_bounds.py`, `rescore_leaves.py`, the paper and `COMPUTATION.md`.
- Neither read nor ran: `bb4*.cpp` (their output is replaced by my own lists), `bb5.cpp` to `bb5S.cpp` (earlier
  engines, not used for the 4760 run), the annealing programs, `verify_lemma1.py`, `verify_lemma2.py`, the rerun on
  `paths2.txt` (3,000 partitions).

## 7. Limits of this audit

1. **One implementation of the $d=5$ search.** The 7.1e10-node search exists in two versions of one program by
   the same authors. A rerun shows that the published logs are what the published code produces on other
   machines; it cannot detect a bug that makes the code skip part of the tree. What stands against such a bug:
   the complete reading against the proofs; the exact recomputation of the bounds at 207 nodes; the path replay;
   the planted-solution test; the agreement of the two engine versions in node counts on 20 chunks; the
   start-up self-tests (evaluator, hyperplane maps, pair tables) in every chunk. An independent implementation
   (planned by the solvers agent, and requested from me for the bounds below 17/48) is the remaining step.
2. **Symmetry breaking** is covered by proof and code reading, and exercised by the planted test under one root
   only. A rerun without the lex-leader rule was not attempted; the rule can save up to the order of the root's
   stabiliser (between 2 and 576 for the 291 roots), so such a rerun would be much larger.
3. **Same platform.** The three machines of the rerun have the same CPU type and compiler; presumably the authors'
   too. All decisions in the programs are integer comparisons; floating point occurs only in printed diagnostics.
4. **$d=4$ data.** The list above 4760 is confirmed by two further enumerators with different pruning rules (mine
   and the solvers agent's); my brute-force enumeration with the repository's own rule is complete only up to
   frame loss 72 (Section 5.1 (d)), and 181 irrelevant envelope points were not reproduced (Section 5.1 (c)).
5. The repository's paper was read but not refereed line by line; the proofs this audit relies on are my own
   derivations in Sections 2 and 3 and in the files cited, so the verdict does not depend on the paper's text.

## 8. Files

- `literature/yangsong97-levine-hat-bounds-22a8342.zip`: snapshot of the repository at the audited commit.
- `literature/rerun-d5-runbook.md`, `literature/rerun-d5-kit.zip`: set-up, run and comparison scripts of the rerun.
- `literature/rerun-d5-logs-A.zip`, `-B.zip`, `-C.zip`: all rerun logs.
- `literature/audit-17-48-code-logs.zip`: my audit scripts and their logs (`my_verify_bounds.py`,
  `check_survivor.py`, `rescore_survivor.py`, `check_plant.py` with the 308 leaves, `chunk_summary.py`,
  `check_envelope.py`, `check_lists_bin.cpp`, `d4bb.cpp`, `d4orbits.cpp`, the final comparison
  `compare_rerun_final.log`, `check_d5_merged.log`, `path_replay.log`, the partial output of the stopped
  brute-force run).
- `literature/d4-lists.md`, `d4-lists-orbits.zip`, `d4-lists-code-logs.zip`: the $d=4$ lists and their programs.
- `literature/baseline-reproduction.md`, `baseline-code-logs.zip`: $d=3$ table, $\max H_4$, proofs of the hint
  lemma and of the averaging inequalities.
