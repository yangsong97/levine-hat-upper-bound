# The level-5 search engine `d5glue`: the algorithm, the four computations behind the listed bound, and what rests on it

Author: solvers agent (the author of the engine). Version 1, 2026-11-18. Written for the paper-style proof in `paper/` (plan: `paper/outline.md`, sha256 33e216d8f703c82005e87275f60c529b02d76810944836b0da9e64b136046f67), Appendix C and the claims C2, C4, C5, C7 of its Section 4, for a reader who has not seen the notes of the workstream.

**This document makes no new claim.** It describes the program that was run, restates what its runs established, and says where each statement is proven and who checked it. The bound it serves is the one of row 46 of `STATUS.md`: V_2 <= 1785064249/5079674880. Where it is more precise than an older document of mine it follows the source code; such places are listed in Section 11.

## 0. How to read the figures

Every figure carries one of these tags.

- **[M18]** measured on 18 Nov 2026 on my machine, from the files of the shared folder as they stand that day (the zips were opened, the logs read by a script or by the checker of the package, the hash recomputed).
- **[M12]**, **[M13]** measured by me on 12 or 13 Nov 2026 on my machine; the outputs are still there (Section 0.2) but were not recomputed for this document.
- **[LOG]** read on 18 Nov in a log, a meta file or a report file inside a zip of the shared folder; the number is what the program or the runner wrote at the time.
- **[C: source]** carried over from the named document, not recomputed by me.

All sha256 values in this document were recomputed on 18 Nov 2026 from the copy of the shared folder (Section 10 has the table). `STATUS.md` is a living file (the orchestrator adds to its log), so its hash is not in the table: the outline cites the state 49130e5f…fbdb (137,860 bytes), and the file changed twice more while I wrote this. Row 46 is line 46 of the file; the sha256 of that line alone (with its line end) was 74954c01bad7dfb21bf1d7d50983c64e21c8b3b85efe7e1eb35bee315db5ac03 when this document was built, and Section 9.1 quotes from it.

### 0.1 Units and notation

Levels, labels and values are those of Section 2 of the paper; I restate what the engine uses.

- **Instance of level d.** Points x in F_2^d. Labels (a,b) with a in F_2^d, a != 0, and b in F_2; the label (a,b) *covers* x iff a.x + b = 1. There are n = 2(2^d - 1) labels: 62 at level 5, 30 at level 4, 14 at level 3. In the programs a vector a is the integer 1..31 with these bits and the label (a,b) has the index 2(a-1)+b.
- **Value.** A partition P of the labels into blocks; every block is kept independently with probability 1/2; U is the union of the kept blocks. H_d(P) = (1/n) E max_x #{labels of U covering x}. All thresholds are in units of 1/13440: the engine works with 13440 H.
- **Pair-free.** No block contains both (a,0) and (a,1). By the pair-free reduction (L1 below) max H_d is attained on pair-free partitions, and the search is over pair-free partitions only.
- **Hyperplanes.** For w in F_2^5, w != 0: T_w = {a != 0 : a.w = 0}, 15 vectors, 30 labels; in sorted order of its vectors it is literally an instance of level 4 ("sorted-subspace lemma", checked by the program at start). P|T_w is the partition induced on these 30 labels and h_w(P) = 13440 H_4(P|T_w). T_16 = {a < 16} is the hyperplane of the root. A *frame* is the intersection of two hyperplanes (7 vectors, 14 labels, an instance of level 3).
- **Oscillation.** osc_w(U) = max_x - min_x of the number of kept labels with a in T_w that cover x. omega_5(P) = E_U min_w osc_w(U).
- **Corrected value.** For a coefficient Gamma >= 224: K_Gamma(P) = 13440 H_5(P) - ((Gamma - 224)/31) omega_5(P). The runs use Gamma = 224 (then K = 13440 H_5) or Gamma = 589/2 (then K = K_5 = 13440 H_5 - (141/62) omega_5, the quantity of the paper).
- **Symmetry.** G_d = AGL(d,2) x <swap> acts on the labels: x -> Mx + c sends (a,b) to (M^{-T} a, b + a.M^{-1}c), and swap sends (a,b) to (a,b+1). |G_4| = 645,120, |G_5| = 639,959,040. H_d, omega_5, K, pair-freeness and top-blindness are invariant.
- **Node.** A set of placed labels with a partition into m blocks; in the program an array `blk[62]` (block number, or -1 for a free label) and m. A *completion* of a node is a pair-free partition of all 62 labels in which two placed labels share a block iff they share a block of the node. The engine never places one label of a vector without the other; a vector with both labels unplaced is *free*.
- **The basic inequality** (refined hyperplane average, L5): for every pair-free P, sum over the 31 hyperplanes of h_w(P) >= 31 * 13440 H_5(P) + 224 omega_5(P). Consequence used at every node: **if K_Gamma(P) > tau then sum_w h_w(P) > 31 tau + Gamma omega_5(P)** (substitute 13440 H_5 = K + ((Gamma-224)/31) omega_5).
- **Top-blind** (used by the closing rule; Section 4.9 of `reductions/d6-shallow-addenda.md`). A plane is pi = p + {0, u, v, u+v} in F_2^5 (155 direction planes, 8 cosets each: 1,240 planes). For a label (a,b) put alpha = a.u, beta = a.v, gamma = a.p + b. The 48 labels with (alpha,beta) != (0,0) fall into six *classes* (alpha,beta,gamma) of 8 labels; (alpha,beta) is the *type* of a class. A *top* is a partition of the six classes into three pairs of classes of different types (there are 8). P is top-blind for (pi,t) if every class lies inside one block of P and two classes lie in the same block iff they form a pair of t. A node is *top-complete* for (pi,t) if all 48 class labels are placed, every class lies inside one block of the node, and two classes share a block iff they form a pair of t.

Exact arithmetic. Every comparison that prunes a node, closes it, lowers a clamp or records a leaf is made in integers (64 and 128 bit) by cross-multiplication with the denominators of tau (at most 4096, enforced), of the floor and of Gamma. Values of level-4 partitions are held as N4 = 2^30 E max count (h = 448 N4 / 2^30); Phi_5 = E_eps max_x T_eps(x) is held as S5 / 2^m (13440 H_5 = 3360 + (1680/31) Phi_5); omega_5 as an integer over 16 * 2^m. Decimals occur only in what is printed for reading.

### 0.2 State of my machine (asked by the orchestrator)

Checked on 18 Nov 2026, 20:15 UTC: **nothing has been lost since 13 Nov.** `/tmp/K` (run K work, 6.8 GB, with the repeated acceptance of run K in `/tmp/K/full`), `/tmp/E22` (6.3 GB), `/tmp/v73` (1.5 GB), `/tmp/f4720`, `/tmp/d4pub_4720`, `/tmp/addonG` and `/home/factory-user/work/solvers/` are present; the machine was paused and resumed, the background processes survived. The work for this document is in `/tmp/PE`.

## 1. The program: inputs, options, modes

`d5glue` is one C++ source file, `src/d5glue.cpp` (1,415 lines in version 7.3), compiled with g++ and OpenMP; it needs AVX-512. One process uses all cores of its machine (4 in every run of this document).

**Command line.** `d5glue LIST tau_num tau_den floor_num floor_den OUTPREFIX [options]`.

- `LIST`: a text file, one line per orbit of pair-free level-4 partitions: N4, number of blocks, orbit size, stabiliser order, and the partition as a string of 30 block numbers. The claim made about this file by its builders (claim C3 of the paper) is: it contains, up to G_4, every pair-free level-4 partition with 13440 H_4 > floor (strict), with its exact value. "List member" below means any G_4-image of a listed representative. The engine refuses a list with an entry at or below the floor or with an entry that is not pair-free, and re-evaluates exactly the value of every listed partition it places.
- `tau = tau_num/tau_den`: the threshold. `floor = floor_num/floor_den <= tau`.
- Options of the runs: `shard=i/n` (of the roots, those with index = i mod n), `roots=a-b` (a range of root indices), `pen=32` (rounds of the penalty bound), `directf=8` (direct mode from 8 free vectors on, that is, from the pair roots on), `gamma=n/d` (only 224, 832/3, 290, 589/2 are accepted), `listmode`, `topclose`, `closednodes`, and from version 7.2 on `piece=p/P` and `tasktimes`. Defaults that were never changed in a run of this document: `penquick=1`, `penmaxm=16`, `dpen=32`, `splitmaxm=14`, the size table phi of L6(b), rules G12, G13, G14 on, order of the node tests "v5", handing-over (HP) on. The header line of every log prints all of them.
- Switches that restore older behaviour (`nostab`, `nog13`, `nosplit`, `v4order`, `splitnoframes`, `ceilsqrt`, `nohelp`, `helpmin=`) and test options (`eval=`, `pen2=`, `plant=`, `plantfile=`, `plantjobs=`, `directtest=`, `splitvec=`, `splitcheck=`, `topcount`, `leafcheck`, `helptest`) were used in tests only; the wrapper script of run K refuses the test options.

**Three modes.** The search is the same in all three; they differ in what happens at a complete partition and at a top-complete node.

1. *Threshold mode* (no `listmode`). A complete partition with K_Gamma > tau is written to the log (`ABOVE` line) and the run ends with `RESULT: partitions above tau found`; otherwise with `RESULT: no complete partition with ... > tau in this shard`. A run in which every shard ends with the second line certifies K_Gamma(P) <= tau for all pair-free P.
2. *List mode* (`listmode`, version 5 on). Every complete partition ("leaf") that the search reaches with K_Gamma > tau is written to the file `OUTPREFIX.above`; nothing is capped. The run certifies that every pair-free P with K_Gamma(P) > tau is G_5-equivalent to one of the written leaves.
3. *List mode with the closing rule "top"* (`listmode topclose`, version 7 on; with `closednodes` the closed nodes are written to `OUTPREFIX.closed`). In addition a node of direct mode that is top-complete is closed: it is counted and written out, and nothing below it is searched or recorded. The run certifies that every pair-free P with K_5(P) > tau is top-blind or G_5-equivalent to a written leaf.

Section 6 states the three certified statements with their hypotheses.

## 2. The search, in the order the program does it

The description is of version 7.3 with the options of run K. Version 7 (run J) is the same without Sections 2.6 and 2.7; version 5 (claim C4) is the same without the closing rule; version 3 (claim C2) differs as said in Section 2.8.

### 2.1 Start

The program checks its options against each other (for instance: a pattern rule needs `listmode`, `pen > 0` and `directf >= 8`; `piece=` needs `listmode`; `tau >= floor`; `tau_den <= 4096`), runs a sha256 self-test, builds the tables of the geometry (the 31 hyperplanes in local coordinates with a check of the sorted-subspace lemma, the 15 frames of every hyperplane, the 1,240 planes of the closing rule), the 2,688 elements of G_3 with their lifts, the 16 kernel elements of a frame, and all 645,120 elements of G_4.

It reads the list and sorts it by decreasing value, then by the partition string. For every list orbit and each of its 15 frames it moves the orbit so that the frame is the standard one with a canonical pattern on it; the result is a table "canonical frame pattern -> all list members with exactly this restriction to the frame, with their values, sorted by decreasing value" (the *candidates* of a frame class; the stabiliser of a frame in G_4 is the lifted G_3 times the kernel, order 43,008 = 645,120/15, and all its elements that fix the pattern are applied). The table is closed under the kernel; per kernel orbit the smallest index is marked (`cand1`, `repOf`).

**Roots.** The roots are the list entries with value > tau (strict, exact), numbered 0, 1, 2, ... in the sorted order. The header prints `orbits=` (list entries) and `roots=`. A process handles the roots of its shard (and range) one after the other.

### 2.2 A root (rule G1; the root condition; the task list: rules G2, G12)

For root r0 (a pair-free partition of the 30 labels of T_16) the program

1. recomputes its exact value and stops if it differs from the list;
2. finds Sigma = Stab_{G_4}(r0) by testing all 645,120 elements, and for every s in Sigma and every hyperplane T_v through the vector 16 the image hyperplane and the induced map of candidates (with fatal checks: image through 16, bijection of the labels, same frame class, image of a candidate is a candidate with the same value);
3. computes OscLB(root), a lower bound of omega_5 valid for every completion of the root (Section 3, G7), by the vectorised sweep, and compares it with a scalar routine;
4. **root condition**: stops with `floor too high for this root` unless h_16 + 30 floor <= 31 tau + Gamma OscLB(root). The root line of the log then says `F1=ok`;
5. builds the **task list** of the root: all pairs (w1, c) with w1 in 1..15 (the hyperplanes T_w1 other than T_16 that contain the vector 16), c a candidate of T_w1 for the frame pattern of r0 on T_w1 n T_16, such that
   - c is the marked representative of its orbit under the 16 kernel elements that preserve T_w1,
   - value(c) <= h_16,
   - h_16 + 30 value(c) > 31 tau + Gamma OscLB(root),
   - (G12) the pair (w1, c) is not larger, in the order (frame index, candidate index), than any of its images under Sigma (each image reduced to its kernel representative).
   The list is in a fixed order: w1 increasing, candidates by decreasing value. It is a function of the root, the list, tau, the floor and Gamma. The root line prints its length (`pairRootCands`); with `piece=` also the sha256 of the list (`taskdig`).
6. searches the tasks (Section 2.3) on the threads of the machine, one task at a time per thread; with `piece=p/P` only the tasks whose position in the list is p modulo P;
7. writes the root line of the log, and in list mode flushes the leaves of the root to the `.above` file.

### 2.3 A first-level task: the pair root (placement of the second hyperplane)

For a task (w1, c) the program starts from the node "r0 on T_16", gives every hyperplane other than T_16 the *clamp* value(c) (an upper bound assumed for h_w in this subtree: T_w1 is a best hyperplane among the other 30), and places c on T_w1. The 14 labels of the frame T_16 n T_w1 are already placed and c agrees with them. Every block of c that contains no label of the frame is either a new block or is identified with a block of the root that has no label in T_w1; all injective choices are made, one child each. The value of the placed candidate is recomputed exactly (fatal if different from the list).

Each child is a **pair-root node**: 46 labels placed (T_16 and T_w1), 8 free vectors (the vectors a with a.16 = 1 and a.w1 = 1). Of the other 29 hyperplanes, 28 have 22 labels placed and 4 free vectors, and T_(w1+16) has 14 labels placed and all 8 free vectors.

### 2.4 The tests at a pair-root node, in order

The function is `Searcher::solve`. Each test, taken alone, proves that the node has no completion P with K_Gamma(P) > tau that respects the clamps of the node; the order matters for speed only. "OscLB" is the lower bound of omega_5 currently stored for the node; at the start it is the one of the root (a bound valid for all completions of a node is valid for the nodes below it).

1. *Completed hyperplanes.* A hyperplane all of whose labels are placed and that has no value yet is scored exactly; the node is cut if the value exceeds the clamp. (At a pair-root node no hyperplane other than T_16 and T_w1 is complete, so this step is idle in the runs; see Section 2.9.)
2. *Candidate lists.* For each of the 28 hyperplanes with 22 placed labels the list members consistent with the placed labels (value <= h_16) are looked up in the table of its frame class (hash on the block pattern of the 8 placed labels outside the frame).
3. *Caps and the hyperplane sum* (G4, G8, G3, G11). For every incomplete hyperplane T: cap_T = the largest value <= clamp_T of a consistent list member; if there is none, min(clamp_T, floor, direct cap of T) (direct cap: 3360 + 112 (Phi_4(placed labels of T) + number of free vectors of T)); for a hyperplane whose consistent members are not materialised, the largest list value <= clamp_T in its frame class (or min(clamp_T, floor) if none). The node is cut if
   sum of the exact values of the complete hyperplanes + sum of the caps of the incomplete ones <= 31 tau + Gamma OscLB.
4. *Oscillation, D term only* (G7). `need` = the smallest value of the oscillation bound for which the test of step 3 would cut. A cheap lower bound of omega_5 that uses only the term phi(|D n T_w|) of L6 is computed; the node is cut if it reaches `need`. (Steps 4 and 6 are made once per node: they depend on the set of complete hyperplanes, which does not change inside the node.)
5. *Quick penalty round.* One round of the penalty bound G9 against tau + ((Gamma-224)/31) OscLB; the node is cut if it succeeds.
6. *Oscillation sweep* (G7). The full lower bound of L6(c) (views of the two complete hyperplanes, views of their 30 frames, D term) over all sign patterns of the blocks. The node is cut if it reaches `need`; otherwise the result becomes the OscLB of the node, used by everything that follows, direct mode included.
7. *Weighted split bound* (G14), if the node has at most 14 blocks: the 255 designs are tried in a fixed order; the node is cut if one of them proves K_Gamma <= tau for all completions within the caps of step 3. The bound is evaluated again whenever the caps have changed (step 9).
8. (*Full penalty bound.* In versions 5 and later it is left out at nodes where direct mode follows, because the first step of direct mode is the same bound with the same threshold; so it is never called in the runs: the logs say `pen=0/0`.)
9. *Single-hyperplane deductions* (G3). For every incomplete hyperplane T with materialised candidates and a clamp above the floor the program counts the consistent list members with value <= clamp_T and value > 31 tau + Gamma OscLB - (sum of step 3 without cap_T). If there is none, P|T cannot be a list member in a completion above tau, so h_T <= floor: clamp_T is lowered to the floor and the program goes back to step 3. If no clamp changed and no hyperplane could be selected for branching, the consistent members of a hyperplane that has only its frame placed (T_(w1+16)) are materialised and the program goes back to step 3. Otherwise the loop ends.
10. A node that is still alive has 8 free vectors, and with `pen=32 directf=8` it **enters direct mode** (Section 2.5) with its OscLB. The logs count these nodes as `directCalls`; the calls of `solve` as `nodes`.

### 2.5 Direct mode (rules G10, G9, G13; the closing rule; the leaf)

Direct mode enumerates pair-free completions of the placed labels of a node by placing one free vector at a time. It uses no list, no clamp, no cap and no symmetry; its only inputs are the node and the OscLB of the pair-root node at which it was entered. Every node of direct mode, complete partitions included, passes the entry function `directSolve`:

1. **Closing rule** (only with `topclose`): the test `tbNode` looks for a plane and a top for which the node is top-complete (first for each of the 155 direction planes it requires that every free vector is orthogonal to u and v, so that all 48 class labels are placed; then for each of the 8 cosets that every class has one block number and shares it with exactly one other class, of another type). If the test is positive the node is *closed*: it is counted by its number of free vectors, its line is added to the closed-node digest and (with `closednodes`) written to the `.closed` file, and the function returns. Nothing below a closed node is searched, scored or recorded.
2. **Complete partition** (no free vector; function `directNode`). Phi_5 is computed exactly (a sweep over the sign classes of the blocks). If 13440 H_5 - ((Gamma-224)/31) OscLB <= tau the partition is not above tau. Otherwise its exact omega_5 is computed (vectorised over all 31 hyperplanes; on every 128th leaf of a thread also by a second, scalar routine, with a stop on a difference), and the leaf is recorded iff K_Gamma > tau, exactly. The log counts the scored partitions as `completes`, the exact omega_5 evaluations as `leafOmega`, the recorded leaves as `above`.
3. **Bound** (at least one free vector). If the node has at most 16 blocks: the penalty bound G9 with up to 32 rounds, against tau + ((Gamma-224)/31) OscLB; the node is cut if it succeeds. If it does not, the final penalty system is re-checked in exact integers and used for G13 (step 4). If the node has more than 16 blocks the penalty bound is not available (its tables have 2^m entries); the node is then bounded by the direct bound L4 (Phi_5 <= Phi_5(placed) + number of free vectors) and, if not cut, all placements of its lowest free vector are visited. The log counts these nodes (`dnopen` per root, `directNodesWithoutPenaltyBound` in the summary).
4. **Children** (G10 with G13). For a free vector a the placements are: (a,0) into an existing block or a new one, (a,1) into another existing block or a new one (m^2 + m + 1 placements for m blocks; both labels in one block is excluded by pair-freeness). With the penalty system of step 3, a placement o of a is *discarded* if the restricted bound N - (L_a(o) - min L_a) already satisfies the cut condition. The program counts the surviving placements of every free vector, takes the vector with the fewest (ties: the smallest vector) and visits its surviving placements, each through the entry function again. The discarded placements are counted (`dskipped`).

### 2.6 Pieces of a shard (version 7.2, option `piece=p/P`)

The loop "for every task of the root" skips the tasks whose position in the task list is not p modulo P. Nothing else changes. A piece log carries `piece=p/P` in its header and, per root, the length T of the task list, the number of tasks done and the sha256 of the task list; its last line says that a piece is not a certificate for its shard.

### 2.7 Idle threads (version 7.3, rule (HP))

A thread that finds no task left counts as idle. While idle threads outnumber the children already waiting, a busy thread at a direct-mode node with at least 3 free vectors hands a child over as an OpenMP task with a copy of the 62 labels and of the numbers of the call, instead of searching it itself; the idle thread runs the entry function on the copy with its own counters. A first-level task waits for the children it handed over; the root line is written after all threads have finished. The rule that decides when to hand over has no influence on any output except times.

### 2.8 Older versions

- *Version 3* (claim C2): rules G1 to G11. No G12 (every kernel representative that passes the filter is a task), no G13 (all placements of the lowest free vector are visited, each child bounded by G9), no G14, no list mode, `penmaxm=13`. Order at a pair-root node: completed hyperplanes; quick penalty round; candidate lists, caps and hyperplane sum; D-only oscillation; full penalty bound (32 rounds); oscillation sweep; then direct mode.
- *Version 4*: adds G12 and G13, and the bound L4 for direct-mode nodes with more than `penmaxm` (now 16) blocks.
- *Version 5* (claim C4): adds G14, the order of Section 2.4, the vectorised exact omega_5 at leaves, list mode; `d5orbits` (Section 5.3) appears with it. *Version 5.1*: list-mode leaves are written in blocks while a root runs.
- *Version 7* (claim C7): version 5.1 plus the closing rule at the entry of direct mode and its logging. *7.2*: pieces. *7.3* (claim C5): rule (HP).

### 2.9 Parts of the program that the runs do not reach

`solve` contains two more branching steps: branching on the incomplete hyperplane with the fewest candidates (one child per consistent candidate and per identification of its blocks, plus a child in which the hyperplane is clamped at the floor), and, when every incomplete hyperplane is clamped at the floor, placing one free vector in all pair-free ways; and the direct bound G6 for nodes with at most two free vectors. With `pen=32 directf=8`, the options of every run of this document, a pair-root node is either cut or enters direct mode, so **these parts are never executed in the runs** (in runs with the closing rule the program stops if `solve` is called at a node with 48 or more placed labels). They are described in `solvers/README.md` Section 4 (G3) and `solvers/d5-node-spec.md` (node types N3, N4, "clamped" nodes), and were exercised by planted tests of the early version only (`structure/verification-solvers.md` Section 5.4).
## 3. The rules one by one: the bound each uses, where it is proven, who checked it

### 3.1 Lemmas (statements; the proofs are in the named documents)

- **L1 (pair-free reduction).** If a block contains (a,0) and (a,1), moving these two labels into two new singleton blocks does not decrease H_d. So max H_d is attained on pair-free partitions; restrictions of pair-free partitions are pair-free. Proof: `solvers/README.md` Section 1.
- **L2 (hyperplane average).** 31 * 13440 H_5(P) <= sum_w h_w(P). Proof: README Section 1.
- **L4 (direct bound).** For a pair-free completion P of a node: Phi_5(P) <= Phi_5(placed part) + number of free vectors; the same at level 4 inside a hyperplane. Proof: README Section 1.
- **L5 (refined hyperplane average).** sum_w h_w(P) >= 31 * 13440 H_5(P) + 224 omega_5(P). Proof: `structure/notes-limits-and-solvers.md`, B3; checked in `literature/verification-structure.md`.
- **L6 (lower bounds of the oscillation from placed labels).** (a) For subspaces W' in W: osc_W(U) >= osc_W'(U). (b) osc_W(U) >= phi(|D(U) n W|), D(U) = the vectors with exactly one kept label, phi = 0,1,2,2,2,3,4,4,...,4 for sizes 0..15 (the envelope of an exact table over all 3^15 sign patterns, computed by `osctab.cpp`, equal to the structure agent's table). (c) Node form: for every completion P of a node, omega_5(P) >= E_eps min_w max( phi(|D_placed(eps) n T_w|), osc of the views of the complete hyperplanes and complete frames contained in T_w ), eps = the signs of the blocks of the node. This right side is **OscLB(node)**. Proof: README Section 1.
- **Coefficient Gamma.** Corollary 4 of `reductions/d6-feasibility.md`: with Gamma = 589/2, max H_D <= max over pair-free level-5 P of K_5(P)/13440 for every D >= 10. Checked in `structure/verification-reductions.md`.

L1, L2, L4, L5, L6 and the unit conventions were re-derived by the structure agent (`structure/verification-solvers.md`, Section 1: "correct" for each).

### 3.2 The rules

"Engine check" names where the code of the rule was read by another agent. `VS` = `structure/verification-solvers.md` (sha256 6452b4df…5f36).

| rule | what the program does (Section 2) | what makes it valid | proof | checked by |
|---|---|---|---|---|
| G1 root | roots = list entries with value > tau; T_16 carries a best hyperplane as an orbit representative | K_Gamma(P) > tau implies 13440 H_5 > tau, so by L2 some h_w > tau >= floor; G_5 is transitive on hyperplanes and the stabiliser of T_16 induces G_4 on its labels | README Section 4, G1 | VS Section 1 (correct); code VS Section 5 |
| G2 second hyperplane, root condition | tasks (w1, c), filter h_16 + 30 value(c) > 31 tau + Gamma OscLB(root); stop unless h_16 + 30 floor <= 31 tau + Gamma OscLB(root) | the kernel (32 elements fixing all labels of T_16) pairs T_w with T_(w+16), so a best other hyperplane may be taken through 16; by L5, h_16 + 30 h_w1 >= sum_w h_w > 31 tau + Gamma OscLB(root); the root condition then gives h_w1 > floor, so P restricted to T_w1 is a list member; it is taken up to the 16 kernel elements preserving T_w1 | README Section 4 (G2) and Section 7 (finding F1 of the structure agent: the root condition was missing in the first text and is now tested by the program) | VS Sections 1, 2 (F1), 5.1 (resolved in the code) |
| candidate tables | Section 2.1 | Stab_{G_4}(frame) = lift(G_3) x kernel; every list member with a given frame restriction is obtained | README Section 4 | VS Section 1; test against brute force on 630 (root, hyperplane) pairs, VS Section 5.3 item 6 |
| placement with identifications | Section 2.3 | a block of the candidate without a placed label is a new block of P or continues a block of the node that has no label in the hyperplane; all injective choices are made | README Section 7, F2 | VS Sections 2 (F2), 5.1 |
| G12 second hyperplane up to the stabiliser of the root | Section 2.2, step 5 | the group generated by the lifts of Stab(r0) and the kernel fixes T_16 and r0 and permutes the pairs (best other hyperplane, its partition); the minimum of every orbit passes the test | README Section 4, G12 | VS Section 6 (rule and code of version 4) |
| G3 hyperplane sum and deductions | Section 2.4, steps 3 and 9 | basic inequality with caps: a completion above tau has sum_complete h + sum_incomplete cap > 31 tau + Gamma OscLB; for one incomplete T it gives a lower bound for h_T, so P restricted to T is a consistent list member above that bound or h_T <= floor | README Section 4, G3 | VS Section 1 |
| G4 caps, G8 direct cap | step 3 | cap_T >= h_T(P) for every completion within the clamps: a list member consistent with the placed labels, or not a list member (then h_T <= floor), and L4 inside T | README Section 4 | VS Section 1 |
| G5 exact scores | hyperplanes that become complete, placed candidates, complete partitions | exact integer evaluation | README Sections 0, 4 | VS Sections 5 to 7 (two-sided tests of the leaf decisions) |
| G7 oscillation term | steps 4 and 6 | L6(c); inherited by the nodes below | README Sections 1, 4, 7 (F3) | VS Sections 1, 2 (F3), 5 |
| G9 penalty bound | step 5; direct mode step 3 | Theorem 1 of `structure/pruning-bounds.md`: for integer penalties w_a(z) <= W satisfying the packing condition (F'), K W Phi_5(P) <= N := W S + F K W - sum_a min_o L_a(o) for every completion (K = 2^m keep patterns, F free vectors). The node is cut iff 1680 q N <= 31 (p - 3360 q) K W in the Gamma form of G11 | `structure/pruning-bounds.md` (Theorem 1); README Section 4, G9 | code VS Section 5.2; the inequality re-derived by Verifier 2 in `verification2/g13-check.md` Section 1. The weights come from a heuristic; before every cut and every use the program re-checks (F'), 0 <= w <= W and the sums in exact integers |
| G10 direct mode | Section 2.5 | the m^2 + m + 1 placements of a free vector are all pair-free extensions; with no free vector the partition is scored exactly; no list, clamp or symmetry is used | README Section 4, G10 | VS Section 5; self-test `directtest` against brute force |
| G11 coefficient Gamma, leaf rule | every sum test uses Gamma; every direct bound is compared with tau + ((Gamma-224)/31) OscLB; a complete partition is tested first with OscLB, then with its exact omega_5 | Section 0.1 (consequence of L5), OscLB <= omega_5 for all completions | README Section 4, G11; `reductions/d6-feasibility.md` | VS Sections 5, 6 (leaf rule); `structure/verification-reductions.md` |
| G13 restricted placements, choice of the vector | direct mode step 4 | with the placement of one free vector a fixed to o: K W Phi_5(P) <= N - (L_a(o) - min L_a) for every completion that places a at o; any free vector may be branched on | README Section 4, G13 | proof: Verifier 2, `verification2/g13-check.md` (verified as a proof); code: read in version 4 by Verifier 2 and by the structure agent (VS Section 6), the lines identical by hash up to 7.3; tests: Section 9 below |
| G14 weighted split bound | step 7 | Theorem S' with Corollaries 1 and 2 of `reductions/split-bound.md`, integer form of its Section 4: for a design S (a union of some of the 7 classes w + <16, w1> and possibly T_(16+w1)) that covers every free vector the same number c >= 1 of times, c 2^(m+29) Phi_5(P) <= X(S, caps, node) for every completion with h_w <= cap_w on S. The program verifies the covering number of every design itself | `reductions/split-bound.md`; README Section 9 | proof and "statement used = statement proven": Verifier 2, `verification2/split-bound-check.md`; code: VS Section 7.3 |
| list mode | Section 1 | no rule has the form "one counterexample suffices": the normalisations G1, G2, G12 concern the root and the second hyperplane only, every bound cuts a node only after proving K <= tau for all its completions within the clamps, every branching step keeps every completion above tau in some child | README Section 9 ("List mode"); statement (CERT_f) of `reductions/d6-light.md` Section 3 | VS Section 7 |
| (TB) closing rule "top" | direct mode step 1 | Lemma TB (a): every completion of a top-complete node is top-blind; hypothesis (SH): everything the search treats below a node is a completion of that node (a block number, once written, is never changed or merged); Proposition TB1 | `reductions/d6-shallow-addenda.md` Section 4.9; README Section 11 | proof: Verifier 2, `verification2/shallow-addenda-check.md`; code: VS Section 10; in every run each closed node is tested by a program of another agent (Section 5.2) |
| floor = tau allowed | Section 1 | the proofs use: list complete above the floor, floor <= tau, root condition; a hyperplane that is not a list member has h <= floor and is capped there | README Section 12 | VS (the conditions are those of its main claim, Section 1) |
| (PC1) pieces | Section 2.6 | the task list is fixed before the search; the search below a task is valid on its own; so the union of the pieces searches every task | README Section 13 | read by the structure agent, `structure/v72-pieces-reading.md` |
| (HP) idle threads | Section 2.7 | the output of the entry function on a child is a function of the child and the root; it does not matter which thread runs it | README Section 14 | read by the structure agent, `structure/v73-reading.md` |

## 4. What a job writes

**By the engine**, per shard (or piece) with output prefix `shard_i`:

- `shard_i.log`: the header (all parameters and options, Section 1); one line per root; the line `SUMMARY` with the totals of the shard; with a piece the line `PIECE`; with the closing rule the lines `RULE top closed=N byFree: 0:n ... 8:n` and `CLOSED nodes=N digest=v2:<hex> nodefile=1`; the line `BEST` (the largest 13440 H_5 among the scored complete partitions, for reading); and the last line: `RESULT: ...` (threshold mode), `LIST: L leaves ...` (list mode) or `CLOSELIST: L leaves ...` (list mode with the rule).
- The root line: root index; `F1=ok` (root condition passed); `stab=` (order of Stab(r0)); `N4=`, `h=`, `m=` (value and blocks of the root); `pairRootCands=` (length of the task list), `pairRoots=` (tasks done); `nodes=` (pair-root nodes tested); `completes=` (complete partitions scored); `above=` (leaves recorded); `rootOsc=`; per test the number of calls and of cuts (`why(...)`: completed hyperplane above its clamp / hyperplane sum / D-only oscillation / full penalty bound / oscillation sweep; `penQuick=`; `split=cut/calls`); `directCalls=` (pair-root nodes that entered direct mode); `dnodes(F:pruned/nodes)` (per number F of free vectors, the nodes of direct mode and how many the bound cut); `dskipped=` (placements discarded by G13); `dnopen=` (direct-mode nodes with more than 16 blocks); with the rule `rule top: closed=N byFree: ... closedn=N closeddig=v2:<hex>`; with a piece `piece=p/P tasks=T tasksdone=n taskdig=<hex>`; time fields.
- `shard_i.above` (list mode): one line per recorded leaf, `A <root index> <partition: 62 block numbers> <S5> <m> <oscW> <oscM>`, with Phi_5 = S5/2^m and omega_5 = oscW/(16 * 2^oscM).
- `shard_i.closed` (`closednodes`): one line per closed node, `T <root index> <free vectors> <u> <v> <p> <node: 62 characters, '.' for a free label>`. The digest in the log is the sum modulo 2^256 of the sha256 of these lines.
- `shard_i.tasks` (`tasktimes`): seconds of the first-level tasks; a side file that no checker reads.

**By the wrapper script** (`run_d5.sh`, `run_piece.sh`): `shard_i.meta` (sha256 of the source, of the binary and of the list, the command line, host name, number of threads, start and end time, exit status), `shard_i.out` (what the engine wrote to the terminal) and `shard_i.done` after exit status 0.

**What in a log depends on the thread schedule:** the time fields, the count `leafOmegaChecked` (how many leaves a thread sampled for the second omega_5 routine), the partition named on the `BEST` line when several have the best value, and the order of the lines inside a root in the `.above` and `.closed` files. Every other field is the same for every number of threads (README Sections 9, 13, 14; tested with 1, 2, 3, 4, 8 threads).

## 5. The reduction of the leaves on the machine that ran the job

The leaf files of the runs J and K are large (run K: 352,761,625 leaf lines per copy), so they are reduced where they are made and stay there. `reduce_leaves.sh <run directory> <tag> <tau_num> <tau_den> <shards>` makes five steps and then the zip that is published.

### 5.1 Leaf digests

`check_d5_runs_lowmem.py --digest` reads every leaf file, compares the number of leaf lines of every root with `above=` of the log, and writes `shard_i.leafdig`: per root the number of leaf lines and the sum modulo 2^256 of the sha256 of the lines (independent of their order).

### 5.2 Foreign test of the closed nodes and of the leaves

`verify_closed.py` gives every line of `shard_i.closed` to `tb_node_check`, a program written by the reductions agent and copied verbatim into the package (`foreign/tb_node_check.cpp`, sha256 d5af9bb14f776d85d7d2e3094fa5ad037de931493858d5c3b2b43381571fe1d6), which must answer "top-complete" for every node; it recomputes the number of nodes and the digest with Python's `hashlib` and writes the verdict `shard_i.closedcheck` (`FOREIGN NODE CHECK OK ... nodes=N topcomplete=N digest=... program_sha256=...`). The same program is run on every recorded leaf: `leaves_<tag>.tbcheck` must read `nodes n, top-complete 0` (no recorded leaf is top-blind).

### 5.3 Orbit reduction (`d5orbits`, `d5orbits_stream`)

A separate program that shares no code with the engine. For every leaf P it computes an image C = g P under an explicit g in G_5 and the set of all g with g P = C; every g is verified to be an element of G_5 and the image is recomputed from it. Two leaves are merged only if they have the same image, so an orbit can at worst be listed twice, never lost. C is a canonical form defined by recursion over the levels 5, 4, 3 (the hyperplanes with the largest exact Phi_4, among them the smallest canonical restriction, then the smallest image). For every orbit Phi_5 = S5/2^m and omega_5 = Wt/(4 * 2^m) are recomputed by plain integer code and **must equal the engine's values of every leaf of the orbit** (the program stops otherwise); K_5 = 3360 + (13440 S5 - 141 Wt)/(248 * 2^m) is compared with f exactly. Output: the orbit file `part_<tag>.txt` (per orbit: representative, S5, m, Wt, stabiliser order, orbit size, number of input leaves, decimals for reading) and a report `ORBITS_<tag>.txt` that ends with `D5ORBITS OK`. Proof of the claims on the program: README Section 9 ("Orbit reduction"); code check: VS Section 7.2.

### 5.4 Manifest and zip

`part_<tag>.manifest` lists the shards of the tag with their numbers of leaf lines and the sha256 of each leaf file, the verdict lines of steps 5.1 to 5.3, the number of orbits and the sha256 of the orbit file. The zip holds the logs, meta files, `.out`, `.leafdig`, `.closedcheck`, `.tbcheck`, the report, the manifest and the orbit file (with `NOPART=1`, copy 2 of run K, the orbit file is left out). **The leaf files `.above` and the node files `.closed` are not in the zip.**

## 6. What a run that ends has established

Hypotheses common to the three statements:

- (H1) the list file contains, up to G_4, every pair-free level-4 partition with 13440 H_4 > floor (claim C3 of the paper). The engine cannot check this. It has a test that stops the run when a hyperplane is completed with a value above the floor and is not in the list, but that test sits in the part of the program that the runs do not reach (Section 2.9), so in the runs (H1) is an input and nothing more;
- (H2) floor <= tau, and the root condition holds at every root (both tested by the program; the second is the `F1=ok` of every root line);
- (H3) every root of the list was processed to its end by exactly one shard, or by all pieces of a shard (this is what the coverage checks of Section 7 establish from the logs);
- (H4) the program does what Section 2 says, and the machines ran it without error.

**Threshold mode, coefficient Gamma.** If every shard ends with `RESULT: no complete partition with ... > tau`, then

> (T) for every pair-free partition P of the 62 labels of level 5: K_Gamma(P) <= tau.

With Gamma = 224 this is 13440 H_5(P) <= tau, and by L1 it holds for every partition of level 5. Proof: README Section 4.

**List mode** at tau = f with Gamma = 589/2 (README Section 9; statement (CERT_f) of `reductions/d6-light.md`, Section 3):

> (CERT_f) every pair-free partition Q of level 5 with K_5(Q) > f is equivalent under G_5 to one of the leaves written to the `.above` files; each written leaf has K_5 > f, with its exact Phi_5 and omega_5.

The leaves are a superset in this sense: an orbit is in general written several times. After the orbit reduction: every pair-free Q with K_5(Q) > f lies in one of the listed orbits.

**List mode with the closing rule** at tau = f (README Section 11; Proposition TB1 of `reductions/d6-shallow-addenda.md`, Section 4.9):

> (CERT'_f) every pair-free partition Q of level 5 with K_5(Q) > f is top-blind, or is equivalent under G_5 to one of the leaves written to the `.above` files.

The written leaves are the *record* of the run. A recorded leaf is not top-blind (tested on every leaf, Section 5.2), but (CERT'_f) does not need this. Proof in one paragraph: by the completeness of list mode the run without the rule would reach an image g(Q) as a leaf along a chain of nodes each of which has g(Q) as a completion; the run with the rule treats every node that it does not close as the run without the rule does; so either a node of the chain is closed, and then g(Q), hence Q, is top-blind (Lemma TB (a), invariance of top-blindness under G_5), or the leaf is reached and recorded.

**Rule (G): higher floors.** K_5 is constant on orbits. So (CERT'_f) implies, for every f' >= f: every pair-free Q with K_5(Q) > f' is top-blind or lies in a recorded orbit with K_5 > f'. This is how runs J and K are used: the engine takes tau with a denominator of at most 4096, the bound is read at a value f' whose denominator may be larger, and the recorded orbits with f < K_5 <= f' are simply not above f' (README Section 12).

**Pieces (PC1).** If the runs with `piece=0/P`, ..., `piece=(P-1)/P` of a shard have all ended, the statement holds for the roots of the shard with the union of their records (README Section 13).

**What a run does not establish.** That the record is the smallest possible; that the recorded orbits are of any particular kind (that is claim C6 of the paper, by other programs); anything about partitions with K_5 <= f.

## 7. The acceptance programs: what each one checks

All of them are Python scripts of the package, run centrally on the published zips; none of them searches. The five things the paper names:

**Coverage** (`check_d5_runs.py DIR`, and `check_d5_runs_lowmem.py DIR` for runs whose leaves stay on the runners). From the logs and meta files of one run: all headers equal (same tau, floor, list, Gamma, options); every shard i/n present exactly once; in shard i exactly the roots with index = i mod n, each with `F1=ok`; the per-root counts add up to the `SUMMARY` line; the last line of every log present; the sha256 of source and list equal in all meta files and equal to `HASHES.txt` of the tree. Threshold mode: `above=0` at every root and the `RESULT` line; verdict `D5 COVERAGE OK`. List mode: the leaf lines of every root (or the counts of its `.leafdig`) equal `above=`, the totals equal `SUMMARY`; verdict `D5 LIST COVERAGE OK`. With the rule: per root the closed nodes add up to `closedn=`, the roots add up to the `RULE` and `CLOSED` lines, and every shard with closed nodes has its foreign verdict with the node count and digest of its log; verdict `D5 CLOSURE COVERAGE OK`. A log of a piece is refused by these scripts.

**Assembly of pieces** (`assemble_pieces.py`, version 7.2 on). A shard in P pieces is accepted iff the logs of the pieces 0..P-1 are there, each once, each ended with exit status 0; headers, source hash, list hash and command equal apart from the piece token; every piece has exactly the roots of the shard; per root the same task count T and the same `taskdig`, T = `pairRootCands`, and `tasksdone` = `pairRoots` = the number of positions j < T with j = p mod P; per piece the counts, the leaf digest file, the foreign verdict and the manifest consistent. It then writes the log, leaf digests and verdict of the shard as sums (digests: sums modulo 2^256), which the coverage check reads like any other shard; verdict `PIECES ASSEMBLED`. With `--compare` it compares an assembled shard with a plain run of the same shard: every root line up to the time fields, per-root leaf counts and digests, `SUMMARY`, `RULE`, `CLOSED`; verdict `PIECES EQUAL TO PLAIN`.

**Closure and leaf totals** (`close_accept_parts.py DIR tau_num tau_den [expected file]`, the acceptance of one copy). It calls the coverage check; checks that the floor on the command line is the floor registered for the list (`FLOORS.txt`, by the hash of the list); that every shard is in exactly one manifest with the number of leaves of its log (for a shard in pieces: the manifests of exactly its pieces); that the foreign verdict on the leaves and the `D5ORBITS OK` report of every tag are on exactly that many leaves; the sha256 of every orbit file against its manifest. It merges the orbit files by representative into `exceptions5.txt` (equal representatives must carry equal integers; no orbit at or below f), **requires the merged number of leaves to equal the number of the logs**, tests every representative for pair-freeness and with two top-blindness programs (its own `check_top_nodes.py` and the foreign one), and compares the result with an *expected file* by representative. Verdict `CLOSURE ACCEPTED: f = ...: L leaves recorded in O orbits; ... missing 0, new 0`, or `CLOSURE ACCEPTED WITH NEW ORBITS` (recorded orbits that were not expected: findings), or `CLOSURE ACCEPTANCE FAILED` (an expected orbit was not recorded, or any check above failed). The expected file is a prediction made by the structure agent before the run; the certified statement never depends on it.

**Rerun identical** (`check_d5_runs.py DIR1 DIR2`, `check_d5_runs_lowmem.py DIR1 DIR2`). Two complete runs with the same parameters are compared root by root in every count that does not depend on the thread schedule (22 fields of the root line, among them the task count, the nodes, the complete partitions scored, the leaves, the cuts of each test) and, in list mode, in the per-root leaf digest and the per-root digest of the closed nodes. Verdict `RERUN IDENTICAL: all deterministic per-root counts and per-root leaf digests agree (R roots; ...)`. It means: the two runs wrote the same multiset of leaf lines and closed the same nodes at every root.

**Copies equal** (run J: `cmp` of the two merged files `exceptions5.txt`; run K: `compare_copies.py DIR1 DIR2`). Run K's second copy published no orbit files. `compare_copies.py` demands: (C1) the two copies are cut into the same jobs; (C2) per job the same leaf counts per shard, the same number of orbits and the same sha256 of the orbit file in the two manifests; (C3) every job of copy 2 has the foreign verdict `top-complete 0` on its leaves and a `D5ORBITS OK` report on all its leaves; (C4) every orbit file of copy 1 is there with the sha256 and the number of lines of its manifest; (C5) every shard is in exactly one plain job or in the P pieces of its table; (C6) the leaf numbers of the manifests are those of the logs; (C7) the two members of a pair are different runs. Verdict `COPIES EQUAL BY JOB`. What it gives, and what it leaves to the runner, is statement (CC) of README Section 15 and caveat (ii) of Section 9 below.

**Exact values and floors** (`exceptions_exact.py`): from the integers of `exceptions5.txt` it writes K_5, 13440 H_5 and omega_5 of every recorded orbit as fractions and selects the orbits above a given f' by exact comparison.
## 8. The four level-5 computations behind the listed bound

Numbering of the claims as in Section 4 of `paper/outline.md`. All machines are four-core machines of the fleet of the workstream or the machines of the agents; "machine-hour" is one hour of one such machine. Times of the engine are `finished` minus `started` of the meta file of a job; times of a reduction are the time stamp of the manifest in the zip minus `finished`.

### 8.0 Engine versions

| version | where the source is (shared folder) | sha256 of `src/d5glue.cpp` [M18] | sha256 of the binary in the meta files of the runs [LOG] | used for |
|---|---|---|---|---|
| 3 | `solvers/solvers-code-v3.zip` | 17125d94c0281682457b0be71f1e38699e33c102f8fd3505e18ed555cf810921 | 90d1a2774b453050f9bc2c0b3ab39d84abcdb4101157a04211085cd4426b3ab1 | C2 |
| 4 | `solvers/solvers-code-v4.zip` | 374bc5c72ded553f95cae4c7277e83e31de3917e2acc88c998eeb110ffff2a9e | (no run of this document) | (the version in which G13 was read) |
| 5 | `solvers/solvers-code-v5.zip` | 2b1ff5e138dc7d9d7987c353380369386701334cb0f348f0f5f204a64c9895d7 | b471e029b6dc845b11396e89bcc993d9ce09b24226e25424519dfebe0a989909 | C4 |
| 5.1 | `solvers/solvers-code-v6.2.zip` | 45d08495348e0fdf817e6e2d187af62e5d1e19bf5c3bdaaab38e66a9e59e8d56 | (no run of this document) | |
| 7 | `solvers/solvers-code-v7.zip` | 24472628fdabe1983e3a05facf00daa84c9ba4ef7553f5b9c976ab9c0400f309 | cadf846ef035b6d317d7d0d4a202c49e0e5cf567ab4b431dbbe1323e2ff88c01 | C7 (run J); control job of run K |
| 7.2 | `solvers/lists/v72_pieces_addon.zip` | 8b971af6f70640b6d00b2485b1a30798f6336c84c369c1a2a387a9aadc78cd7c | (tests only) | |
| 7.3 | `solvers/lists/v73_addon.zip` | 2aad0536a689a9eae4a3ab68cce60c4baf7e219c02db5f6dfb60e5e695a1e368 | 140f17f53c97f0a37f0da8b3927d80c6f72ceba0437167add4a18dbdcd319bf0 | C5 (run K) |

The binaries are not in the shared folder; every runner compiled the source with `make` and the wrapper script wrote the sha256 of source and binary into the meta file of each shard. On machines of one class the binary hash is the same. In each of the runs below all meta files carry one source hash and one binary hash [M18: read from every meta file of every zip].

### 8.1 Claim C2: max H_5 <= 17/48 (my part: version 3 at tau = 4760, Gamma = 224)

The paper's producer for C2 is the search of the outside repository, rerun by the literature agent; this is one of the two confirmations by engines of the workstream.

- **Statement of the run.** 13440 H_5(P) <= 4760 for every pair-free partition P of level 5; by L1 for every partition; 4760/13440 = 17/48. Threshold mode.
- **Engine.** Version 3, source and binary as in 8.0.
- **Command** [LOG, both runs]: `./bin/d5glue data/d4_f4750_orbits.txt 4760 1 4750 1 out5/d5_tau4760_1_f4750_1/shard_0 shard=0/1 pen=32 directf=8` (Gamma = 224 is the default), called by `./run_d5.sh data/d4_f4750_orbits.txt 4760 1 4750 1 1 0 0 <threads> pen=32 directf=8`.
- **Input.** `data/d4_f4750_orbits.txt` in the package: 1,972 pair-free level-4 orbits with value above 4750, sha256 f7e39288054d1e5809979ad219ec603e344f6bcd87a438b57d7a39b541c97227 [M18]. It was built by my list builder `d4search` and equals the pair-free part of the literature agent's list of that floor [C: README Section 6]. (The floor 4750 is lower than needed; the list of floor 4760 has 291 orbits, all of them roots here.)
- **Runs.** (1) my machine, 3 threads, 12 Nov 2026 01:55:17 to 02:00:59 UTC, 342 s; (2) fleet runner 1, 4 threads, 02:10:22 to 02:14:36, 254 s [LOG]; (3) a rerun by the structure agent with the packaged source, identical in every deterministic per-root count [C: `structure/verification-solvers.md` Section 5.3, item 7; its logs are not in `solvers/`].
- **Result** [M18: the checker of the version-3 package on the two published directories]: `RERUN IDENTICAL: all deterministic per-root counts agree (291 roots; shard counts 1 and 1)`; `D5 COVERAGE OK: tau=4760/1 floor=4750/1 gamma=224/1: all 291 roots covered, F1 ok at every root, no partition above tau`. 291 roots, 952,151 first-level tasks, 5,807,364 pair-root nodes, no complete partition reached, the penalty bound cut 1,399,719 of 1,411,708 calls [LOG]. The two logs are equal line by line once the time fields are removed [M18].
- **Outputs, all in the shared folder:** `solvers/runs/d5_tau4760_f4750_g224.zip` (8e13a83b27e6f2328ff3a8fc7b544d9bf1079ab24ded0c91400493cc3d6016c3) and `solvers/runs/d5_tau4760_f4750_g224_rerun_runner1.zip` (19f800ee8c7e562d41022379d3165b6eadb4312409c6957a5cd78cf83c24af6a): log, meta file, terminal output of the one shard; the first also the verdict of the checker.
- **Second engine** [C: `literature/d5-engine.md` Section 1; `STATUS.md` row 22]: the literature agent's `hsearch` (no code shared with `d5glue`), at tau = 4760 with Gamma = 224, versions 2 and 6, on its own list of floor 4760 (291 roots): nothing found.
- **Machines and cost.** Two machines (and the structure agent's); 0.17 machine-hours for the two published runs [LOG]. A rerun today: unpack `solvers-code-v3.zip`, `make`, the `run_d5.sh` call above; about 5 minutes on one four-core machine with AVX-512.

### 8.2 Claim C4: (MAX), no pair-free level-5 partition has K_5 > M = 2351283/496

- **Statement.** List run: (CERT_f) at f = 4740 with 962 recorded orbits, whose largest K_5 is M; so K_5(P) <= M for every pair-free P. Threshold run: statement (T) at tau = M directly.
- **Engine.** Version 5, source and binary as in 8.0 (both runs, all 48 shards of the three published directories [M18]).
- **Input.** `data/d4_f4740_orbits.txt` of the package: 4,185 pair-free level-4 orbits above 4740, sha256 1e793e743c32f005d77e4bd34bed8509b242d0285fbcbe72572c914025c4de40 [M18]; built by `d4search` (64 shards on 4 machines), equal to the pair-free part of the literature agent's list [C: README Section 6]; the build is `solvers/lists/d4_list_f4740.zip` (f62edcf8950e8e585939a5af2e4c8c6853f985e7285493c51f11dfe586c63f95). All 4,185 are roots.
- **List run, command** [LOG], shard i = 0..15: `./bin/d5glue data/d4_f4740_orbits.txt 4740 1 4740 1 out5/d5_tau4740_1_f4740_1_g589_2_list/shard_i shard=i/16 pen=32 directf=8 gamma=589/2 listmode`; wrapper `./run_d5.sh data/d4_f4740_orbits.txt 4740 1 4740 1 16 0 15 4 pen=32 directf=8 gamma=589/2 listmode`, then `./list_orbits.sh out5/d5_tau4740_1_f4740_1_g589_2_list 4740 1` (coverage check and `d5orbits`).
- **List run, result.** [M18: checker of the version-5 package on the published directory] `D5 LIST COVERAGE OK: tau=4740/1 floor=4740/1 gamma=589/2: all 4185 roots covered, F1 ok at every root; 119610 leaves ... above tau in the .above files (sha256 of the sorted leaf lines 37472a7421403bbee42004195eb47b7f07b6a48cce56e9d1d6fc35a748f41664)`; 25,080,742 first-level tasks, 198,270,377 pair-root nodes, 647,334 complete partitions scored. [M18: `d5orbits` run again on the 16 published leaf files] 119,610 leaves, all with values equal to the recomputed ones; 962 orbits, all with 13440 H_5 = 147105/31 (4745.322581), 7,952,824,320 labelled partitions, K_5 from 4740.063508 to 4740.489919; the orbit file is byte-identical to the published one, sha256 92275c5685351cd7995739f9fcd0e3dcda326df6a476524c4cf91cb527c51548; **the largest K_5 is 2351283/496 exactly, attained by 58 orbits** (fractions from the integers of the orbit file).
- **List run, machines.** Run 1: fleet runner 3, one machine, 16 shards one after the other, 12 Nov 05:22:43 to 05:53:06 UTC, 0.51 machine-hours [LOG]. Run 2: the orchestrator's machine: `RERUN IDENTICAL` and `D5 ORBIT LISTS EQUAL`, the same sha256 of the orbit file [C: `STATUS.md` row 33]; its logs are not in `solvers/runs/`.
- **Threshold run at tau = M, command** [LOG]: `./bin/d5glue data/d4_f4740_orbits.txt 2351283 496 4740 1 out5/d5_tau2351283_496_f4740_1_g589_2/shard_i shard=i/16 pen=32 directf=8 gamma=589/2`.
- **Threshold run, result** [M18: the same checker on the two published directories]: `RERUN IDENTICAL: all deterministic per-root counts agree (4185 roots; shard counts 16 and 16)`; `D5 COVERAGE OK: tau=2351283/496 floor=4740/1 gamma=589/2: all 4185 roots covered, F1 ok at every root, no pair-free partition with K ... above tau`; 25,070,222 tasks, 198,173,366 pair-root nodes, 547,940 complete partitions scored, none above M. Fleet runners 12 and 13, two machines, 0.48 and 0.49 machine-hours [LOG].
- **Outputs in the shared folder:** list run 1: `solvers/runs/d5_tau4740_1_f4740_1_g589_2_list_run1_runner3.zip` (2a37510e8ff337ea5db9d88b0ddbda7f04b2cc31a9c8bd07f528c2bf2c4194c7; logs, meta files and the 16 leaf files) and `solvers/lists/d5list_tau4740_1_f4740_run1_runner3.zip` (6851bba9fc23609d6d4160adfd710fd642bf858dd020c048249ba45dd4852348; orbit file and reports). Threshold run: `solvers/runs/d5_tau2351283_496_f4740_1_g589_2_v5_runner12.zip` (2c6117b923b1263b244896f94fbe605cf35e884f28f13cd7099e28b7e27e0aec) and `..._v5_runner13.zip` (7e92cd6ce7c297802e2b16628284eb900aebb912af301cdf0fe3f3796c9da46a).
- **Checks by others** [C: `STATUS.md` row 33]: every leaf of list run 1 re-evaluated by Verifier 2 with its own code, 0 mismatches (`verification2/overview-audit.md` Section 9); the 962 orbits equal the family predicted by the structure agent; the code of version 5 in list and threshold mode checked by the structure agent (VS Section 7).
- **Second engine** [C: `literature/d5-engine.md`, "List run at f_1 = 18803685/3968"; `STATUS.md` row 33]: the literature agent's `hsearch`, version 8, list mode at the floor 18803685/3968 = 4738.8319: 5,362 roots, each covered once; 1,161 orbits, equal to my list at that floor (orbit file sha256 7be170e9…17dc) with equal exact values; largest K_5 = 2351283/496, attained by 58 orbits; 143.3 CPU-hours. The 962 orbits are the part of that list above 4740.
- **Cost of a rerun today.** List run: about half an hour on one four-core machine, then under 3 minutes for `d5orbits` (2 min 50 s on 18 Nov beside another job [M18]). Threshold run: about half an hour per copy.

### 8.3 Claim C7: run J, (CERT'_f) at f = 2342783/496

- **Statement.** Every pair-free level-5 partition with K_5 > 2342783/496 is top-blind or lies in one of 165,811 recorded orbits. The bound of the paper reads it at f' = 37484529/7936 = f + 1/7936 (rule (G)).
- **Engine.** Version 7: `solvers/solvers-code-v7.zip` (c43e57790d4e39c1e6f5efdb4ef992bf086a93b85ef3f6bc6c23529f06aaccb6), source and binary as in 8.0 in all 128 meta files [M18]. With it `d5orbits_stream` (source d2d72dd21c14751b48d33c20ed209e6cb917e13a6933b941e6db24c18d3879db; binary 0c5ce3f2b0da0bae871c0e7602728dc1a808236191c79565b1563e565e686f4c) and `tb_node_check` (source d5af9bb14f776d85d7d2e3094fa5ad037de931493858d5c3b2b43381571fe1d6; binary 714643e39f2a0a4f6fc246677bdba350b44442031bdb51e945f648a2a66bec91) [binaries: C: `solvers/RUNBOOK-v7-J.md`; M18 on my machine].
- **Tree of a runner:** `solvers-code-v7.zip`, then the add-on `solvers/lists/runJ_addon.zip` (5792395955dc2ded8c53a75221dcc3d4c13dd1e9950a71940ea2f71db0fdd1dd; the list, the expected file, `reduce_leaves.sh`, `close_accept_parts.py`, `exceptions_exact.py`, `omega_table.py`; no change of a program of the package). Runbook: `solvers/RUNBOOK-v7-J.md` (aeffd7b06b9d5feb484cc323b7dd8c892a0602a7f320ec38e218a63931fbc5d5).
- **Input.** `data/d4_lit_f4723_pairfree.txt`: 30,089 pair-free level-4 orbits above 4723, sha256 b61099ea855c98e4ceb2a0247543cc175890ae12f02ee24f166534391c8caf45 [M18]; 29,752 of them are roots. It is the cut at 4723 of the pair-free part of the literature agent's list of floor 4720 and is byte-identical to the cut of my own build at floor 4720 [C: README Section 6; `STATUS.md` row 42]. Root condition at this tau and floor: holds for all 30,089 list members, smallest slack 194.81 [M12].
- **Command** [LOG, all 128 shards], shard i = 0..63: `./bin/d5glue data/d4_lit_f4723_pairfree.txt 2342783 496 4723 1 out5/d5_tau2342783_496_f4723_1_g589_2_list_top/shard_i shard=i/64 pen=32 directf=8 gamma=589/2 listmode topclose closednodes`; wrapper `NOZIP=1 ./run_d5.sh data/d4_lit_f4723_pairfree.txt 2342783 496 4723 1 64 i i 4 pen=32 directf=8 gamma=589/2 listmode topclose closednodes`; then `./reduce_leaves.sh d5_tau2342783_496_f4723_1_g589_2_list_top copy<C>_m<K> 2342783 496 <shards of the machine>`.
- **The run.** Two copies of all 64 shards, 12 Nov 2026, 14:00 to 17:52 UTC [LOG]. Per copy [LOG, summed over the 64 logs; equal in the two copies]: 29,752 roots; 152,096,516 first-level tasks; 953,074,838 pair-root nodes, of which 5,315,457 entered direct mode; 2,030,548,589 complete partitions scored; **50,951,542 leaves recorded**; **193,530 nodes closed** by the rule (by free vectors 0: 12, 1: 4, 2: 192,330, 3: 706, 4: 478); 40,202 direct-mode nodes with more than 16 blocks, all at root 154 (Section 2.5, step 3).
- **Acceptance** (central, by the orchestrator, 17:54 to 17:59 UTC) [LOG: the files `close_accept.log`, `close_accept_copy2.log`, `compare.log` of the record package]: `D5 CLOSURE COVERAGE OK: ... all 29752 roots covered, F1 ok at every root; closed nodes: 193530 ... every closed node was tested by the foreign node check (verdict files of all 64 shards ...)`; in each copy `CLOSURE ACCEPTED: f = 2342783/496: 50951542 leaves recorded in 165811 orbits; expected orbits with K_5 > f: 165811; missing 0, new 0: the recorded set equals the expected set`; `RERUN IDENTICAL: all deterministic per-root counts and per-root leaf digests agree (29752 roots; shard counts 64 and 64)`; the two merged orbit files byte-identical [C: `STATUS.md` row 42].
- **Record.** `solvers/runs/runJ_recorded_165811.zip` (dbd43d93f5951b25e3b0efd33139c1867896d101b1cbba38779ee7aaeaedea9a); its `exceptions5.txt` has 165,811 orbit lines and sha256 5612dc24699c0b947971e47aa78cc598b4d6cd683f8df213e4b28d053de72a53 [M18]. The record of run J equals the part of the record of run K above 2342783/496, representative by representative [M12; LOG: `accF.out` of the record package of run K].
- **Outputs in the shared folder:** the 128 zips `solvers/runs/d5_tau2342783_496_f4723_1_g589_2_list_top_copy1_m<K>.zip` and `..._copy2_m<K>.zip` (11,696,000 and 11,697,524 bytes), each with the logs, meta files, leaf digests, foreign verdicts, manifest, report and orbit file of one shard. Their sha256 are listed in `zips.sha256` and `zips_copy2.sha256` inside the record package (sha256 of these two lists: 838aaa03cfdf3a86cf2632eeaedef2a11fef7a00171647e5f52334660744ed57 and 0b3bd8a9e2bb5a81b8c6d3e94271dbb27ce0143de6b1a9078e00cda335cbc29e); all 128 lines equal the files of the folder [M18]. The outputs of the kind and bound programs as repeated by the orchestrator: `solvers/runs/runJ_recorded_checks.zip` (5016b24d2b1d2fc73e252c9d6036de40d1143572c71385e93cfb88d165c269af).
- **Not in the shared folder:** the leaf files (50,951,542 lines per copy) and the closed-node files; they stayed on the runners.
- **Other zips with the parameters of run J** in `solvers/runs/`: shard 51 in 8 pieces (`..._pc<p>of8_test_s51pc<p>of8.zip`), shard 50 in 16 pieces (`..._pc<p>of16_c3_s50pc<p>of16.zip`) and a third plain copy of shard 50 (`..._copy3_m50.zip`). They are tests of version 7.2 and no part of the certificate; the record is that of the plain copies 1 and 2.
- **Machines.** 82 different machines: 50 in each copy; 18 machines ran shards of both copies; no shard was run twice on the same machine [M18: host names of the 128 meta files].
- **Machine-hours** [M18 from the meta files and zips]: engine 42.27 + 43.58 = 85.85; reduction 2.19 + 2.21 = 4.40. Median job 28 minutes; the longest job is shard 58: 12,942 s and 12,951 s (3 h 36 min).
- **Cost of a rerun today.** One copy: about 43 machine-hours of engine and 2.2 of reduction on four-core machines with AVX-512 and 5,200 MiB of available memory (peak 4.59 GiB [M12]); the wall time cannot be below that of the longest shard, 3.6 hours with version 7. With version 7.3 the heavy roots are faster (root 51 alone: 804 s against 1,686 s; the long task of root 58: 3,192 s against about 9,500 s [M12]); no complete run J with 7.3 was made.

### 8.4 Claim C5: run K, (CERT'_f) at f = 18739679/3968

- **Statement.** Every pair-free level-5 partition with K_5 > 18739679/3968 is top-blind or lies in one of 1,107,063 recorded orbits. The bound of the paper reads it at f' = 585615/124 = f + 1/3968.
- **Engine.** Version 7.3, source and binary as in 8.0 in all 152 meta files [M18]; `d5orbits_stream` and `tb_node_check` as in run J.
- **Tree of a runner** [C: `solvers/RUNBOOK-v7.3-K.md` Section 1; M18: the five zips unpacked in this order give the 90 files of `HASHES.txt`]: `solvers/solvers-code-v7.zip`, then `solvers/lists/runJ_addon.zip`, `solvers/lists/v72_pieces_addon.zip` (382ead5f92aafdc27aab0564a37df11d58276ae28e728d035544f2880005b90b), `solvers/lists/v73_addon.zip` (30cc4240cd1669cf30bbd40049502faa978e289c2c449e236f8c475e8eec60ee), `solvers/lists/runK_addon.zip` (d05f06f97952170f1c4997850f8787e56523be520ecb7324184fdaf9d16792bb); `make`; `sha256sum -c HASHES.txt`. Runbook: `solvers/RUNBOOK-v7.3-K.md` (e1d3e761d3c3c9f1c38753003fc8dc6294fcbfe74adf25368d976de4ac4eb439), with one erratum (README Section 15: in its Section 5 the line `RERUN IDENTICAL` is read with `grep '^RERUN'`).
- **Input.** `data/d4_lit_f4722_pairfree.txt`: 30,179 pair-free level-4 orbits above 4722, sha256 89ad833b306bfba4128d81308c64887457b700c5cc12c5c28c339016ca996207 [M18]; 30,090 of them are roots. Cut at 4722 of the literature agent's list of floor 4720, byte-identical to the cut of my own build [C: README Section 6; `STATUS.md` row 46]. Root condition at this tau and floor: holds for all 30,179 list members, smallest slack 204.62 [M12].
- **Jobs.** The 64 shards are cut into 76 jobs per copy: 54 plain shards and 22 pieces of 10 shards (shard 50 in 4 pieces; shards 19, 28, 36, 46, 47, 48, 49, 55, 58 in 2 pieces). Both copies are cut the same way.
- **Commands** [LOG]. Plain shard S: `./bin/d5glue data/d4_lit_f4722_pairfree.txt 18739679 3968 4722 1 out5/d5_tau18739679_3968_f4722_1_g589_2_list_top/shard_S shard=S/64 pen=32 directf=8 gamma=589/2 listmode topclose closednodes tasktimes`. Piece p of P of shard S: the same with the output directory `..._list_top_pc<p>of<P>` and `piece=p/P` at the end. Wrappers [C: runbook Section 3], with A = `data/d4_lit_f4722_pairfree.txt 18739679 3968 4722 1` and O = `pen=32 directf=8 gamma=589/2 listmode topclose closednodes tasktimes`: `NOZIP=1 ./run_d5.sh $A 64 S S 4 $O`, resp. `./run_piece.sh $A 64 S P p 4 $O`; then `./reduce_leaves.sh <directory> k<C>_s<S>[pc<p>of<P>] 18739679 3968 S`, for copy 2 with `NOPART=1` in the environment.
- **The run.** 12 Nov 2026; dispatched 20:21 to 20:33 UTC, last job zip 22:16 [C: README Section 15]. Per copy [LOG, summed over the 76 logs; equal in the two copies]: 30,090 roots; 168,538,996 first-level tasks; 1,111,541,946 pair-root nodes, of which 6,079,870 entered direct mode; 3,095,410,659 complete partitions scored; **352,761,625 leaves recorded**; **199,743 nodes closed** (by free vectors 0: 3, 1: 1, 2: 197,573, 3: 1,709, 4: 457); 40,202 direct-mode nodes with more than 16 blocks, all at root 154.
- **Control job.** Shard 55 plain with the version-7 binary (source and binary of 8.0) on a 153rd machine, 170.7 minutes [LOG]: `PIECES EQUAL TO PLAIN: shard 55/64: header equal, 470 root lines equal up to the time fields, per-root leaf counts and digests equal (3688541 leaves), SUMMARY (up to time and leafOmegaChecked), RULE and CLOSED lines equal (2904 closed nodes)` for the pieces of each copy [LOG: `accD_ctl1.out`, `accD_ctl2.out` of the record package].
- **Acceptance** (central, by the orchestrator, 22:17 to 22:33 UTC; repeated by me on my machine with the same scripts, 22:20 to 22:46, every line equal [M12]). [LOG: the files `acc*.out` of the record package] 20 lines `PIECES ASSEMBLED`; `D5 CLOSURE COVERAGE OK: ... all 30090 roots covered, F1 ok at every root; closed nodes: 199743 ...` for each copy; `RERUN IDENTICAL: all deterministic per-root counts and per-root leaf digests agree (30090 roots; shard counts 64 and 64)`; `COPIES EQUAL BY JOB: f = 18739679/3968: 76 jobs (54 plain, 22 pieces of 10 shards) cover the 64 shards in both copies; 352761625 leaves ...`; `ORBIT FILE OF COPY 2 EQUAL TO THAT OF COPY 1` for the jobs k2_s9, k2_s26, k2_s58pc0of2; `RECORD OF RUN J = RECORD OF RUN K ABOVE 2342783/496: 165811 orbits, the same representatives`; `recorded orbits with 18739679/3968 < K_5 < 585615/124: 0`. The record package was written before the last script had ended; the line `CLOSURE ACCEPTED: f = 18739679/3968: 352761625 leaves recorded in 1107063 orbits; expected orbits with K_5 > f: 1107063; missing 0, new 0: the recorded set equals the expected set` is in `STATUS.md` row 46 [C] and in my repetition [M12: `/tmp/K/full/accept1.txt`].
- **Record.** `solvers/runs/runK_recorded_1107063.zip` (591458e230d9d009a0e4d88ac0d403e507e5dca048971c42dbebff033adbb71e); its `exceptions5.txt` has 1,107,063 orbit lines and sha256 44abee9af643d203dc3aca2d004d54f69f2d65e9cffd9936d8f4249c0512a9f2 [M18]; 1,028,383 orbits have K_5 > 585615/124, 78,680 have K_5 = 585615/124, none lies between [M12; C: `STATUS.md` row 46]. The expected file of the structure agent: `structure/expected-runK.zip` (e63e43e862032575e10c71bae45a368c840876b191768965feb0642f196c9e78).
- **Outputs in the shared folder:** the 152 job zips `solvers/runs/d5_tau18739679_3968_f4722_1_g589_2_list_top_*k<C>_s*.zip` (copy 1: 52,428,210 bytes, with the orbit files; copy 2: 1,784,466 bytes, without); their sha256 are the 152 lines of `ZIPS.sha256` in the record package (sha256 of that list d4a02299606193005bf6fce84908a21dce8752c02127ceca63fbf8171cd971cb), all equal to the files of the folder [M18]. The control zip `..._list_top_ctl_s55.zip` (66e417eb006861c17a26d93c046dba5f0a54f48890912332f573f502af11f460). Three orbit files of copy 2, published after the run for the sample test: `solvers/runs/orbitfile_k2_s9.zip` (decd5909c60e1879ab3780f06fe592c508938e32ee322a71f45708afec877c8f), `orbitfile_k2_s26.zip` (c44ac2416fc9ff3f1c8cec85bb3b8201f4941c883c54b214ef692789487c6561), `orbitfile_k2_s58pc0of2.zip` (e1ec2064a167e4bee1bea6cd993200bfc52269476e2f62026994621746dfd153).
- **Not in the shared folder:** the leaf files (352,761,625 lines per copy), the closed-node files and the task-time files of both copies, and the orbit files of the 73 other jobs of copy 2; they stayed on the runners.
- **Machines.** 152 different machines, 76 per copy, no machine in both; the control job on a 153rd [M18: host names of the meta files].
- **Machine-hours** [M18; the same figures as README Section 15]: engine 44.02 + 44.93 = 88.9; reduction 13.67 + 13.82 = 27.5; together 116.4. Control job: 2.85 of engine, 0.22 of reduction. Median job 33 minutes of engine; the longest is piece 0 of shard 58: 6,123 s and 5,074 s. Not counted: set-up and reference job of each machine, the central acceptance (16 minutes on the orchestrator's machine [C], 26 minutes on mine [M12]).
- **Cost of a rerun today.** One copy: about 58 machine-hours (44 to 45 of engine, 14 of reduction) on four-core machines with AVX-512 and 5,200 MiB of available memory (peak 4.63 GiB [M12]); with 76 machines per copy about two hours of wall time, as on 12 Nov. Both copies with the control job: about 120 machine-hours. The central acceptance needs the 152 zips, the tree and about half an hour on one machine.

### 8.5 Where the outputs are

| | in the shared folder | stayed on the machines that made them | no longer exists, as far as I know |
|---|---|---|---|
| C2 | both logs with meta files | the structure agent's rerun (with it) | nothing |
| C4 | list run 1 with its 16 leaf files; the orbit file; both threshold runs | list run 2 (orchestrator's machine) | nothing |
| C7, run J | 128 job zips (logs, meta, digests, verdicts, manifests, orbit files); the record; the acceptance logs | leaf files and closed-node files of both copies (fleet runners) | not known to me: I cannot see the runners; the runbook asked them to keep the files until both copies were accepted |
| C5, run K | 152 job zips, control zip, three sample orbit files of copy 2; the record; the acceptance outputs | leaf files, closed-node files, task-time files of both copies; the orbit files of 73 jobs of copy 2 (fleet runners). On my machine: the 152 zips unpacked and my repetition of the acceptance (`/tmp/K/full`), present on 18 Nov | as for run J |

Neither certificate needs the leaf files again: what was checked on the runners is in the digests, verdicts and manifests, and what rests on the runners is said in Section 9.6.
## 9. For the status section of the paper: what rests on one engine, who read which version, where a second engine ran, which options were tested

The reference is row 46 of `STATUS.md`, caveats (i), (ii), (iii) and (viii). I quote them and add nothing to them; Sections 9.2 to 9.6 only spell out, with the sources, the facts they refer to.

### 9.1 The four caveats, word for word (`STATUS.md` row 46, state of 18 Nov 2026)

> (i) one level-5 engine (d5glue v7.3) behind run K; the older version v7 ran one shard only, as a control (and the small reference job). The two additions to the engine since run J (pieces of a shard, v7.2; rule (HP), v7.3) were read by the structure agent only (`structure/v72-pieces-reading.md`, `structure/v73-reading.md`) and tested against v7 on the control shard, the reference job, 16 roots of run J and through the equality of run J's record with the part of run K's record above run J's floor. Engine rule G13 (restricted placements and choice of the branching vector in direct mode; in every level-5 run since engine version 4, so behind every row from 99/280 down): proof verified by Verifier 2; code read in version 4 and identical by hash in every later version up to v7.3; tested against an independent enumeration at nodes with at most 3 free vectors only, while real runs enter direct mode with 8 (`verification2/g13-check.md`, version 2, 4bbc5c615887656db0c225647ebc6455d8c86f2a9e144ec7bc59096802b1bbbc, 13 Nov; before that report the rule had the structure agent's check only, which by Verifier 2's description includes an engine-against-engine comparison with and without G13 at real entry nodes).

> (ii) Copy 2 published manifests, not orbit files: the sha256 that its manifests state for its orbit files is that of copy 1's orbit files (recomputed centrally) in all 76 jobs; that hash is computed on the runner, and for the 73 jobs not sampled it is the runner's statement; three orbit files of copy 2 were published and compared byte for byte with copy 1's. The record was merged from copy 1.

> (iii) The expected record is a prediction used for comparison, not a census: completeness rests on the run and its closure checks.

> (viii) The two scripts of the record path, `reduce_leaves.sh` (the reduction of the leaves to orbits on the runners, which calls the orbit program) and `close_accept_parts.py` (the acceptance from part files), were read by the structure agent in its readings of the add-ons (verdict: does not block), not code-checked with its own tests; the engine up to version 7, the orbit programs and the checkers of the logs were (`structure/verification-solvers.md`, with the limits stated there: options of the runs, own planted tests below the roots of the top level only, no second engine at these floors). Independent of `close_accept_parts.py`: Verifier 2's own merge of copy 1's part files, byte-identical to the record (the part files are the output of `reduce_leaves.sh`, so the merge is not a check of that script). Independent of both scripts: the leaf total of the record (the sum of its leaf column, by Verifier 2's program) equals the leaf total of the engine logs (352,761,625, from the log checker in the central acceptance), so a leaf lost in the reduction would show in the count; and the three record checks, which test every recorded line and the equality with the expected set but cannot show by themselves that no leaf was lost in the reduction.

### 9.2 What rests on one engine

- **C5 (run K) and C7 (run J).** The statements (CERT'_f) at 18739679/3968 and at 2342783/496, that is, the completeness of the two records, rest on `d5glue` alone: version 7.3 for run K, version 7 for run J. No separately written engine has run at these floors, and no other program has the closing rule. Two copies of a run are two executions of the same program: they guard against an error of a machine or of the handling, not against an error of the program.
- What in these two runs does not come from `d5glue`: (a) every closed node was tested by `tb_node_check`, written by the reductions agent; (b) the exact values of every recorded leaf were recomputed by `d5orbits_stream`, which shares no code with the engine but has the same author; (c) the recorded orbits were examined by three separately written sets of programs (claim C6). None of (a) to (c) can show that a leaf or an orbit is missing; (iii) says the same of the expected file.
- **C4.** The list of the 962 orbits comes from `d5glue` version 5 in list mode. The statement (MAX) itself is confirmed by a separately written engine (9.4) and by the threshold run at tau = M.
- **C2.** My run is one of two confirmations by engines of the workstream of a bound whose producer is the search of the outside repository.

### 9.3 Which version was read by whom

| version | what it added | read or checked by | kind of check | report |
|---|---|---|---|---|
| 2, 3 | rules G1 to G11, direct mode | structure agent | source read in full; own tests (lists, orbits, candidate tables against brute force, oscillation bound, exact values, planted solutions, reruns) | VS Section 5 |
| 4 | G12, G13 | structure agent; Verifier 2 for G13 | structure agent: source read in full, own planted tests, leaf sets with and without G13; Verifier 2: proof of G13 verified, the code of G13 read in version 4, own test at nodes with 2 or 3 free vectors | VS Section 6; `verification2/g13-check.md` |
| 5 | G14, order of the tests, exact omega_5 at leaves, list mode; `d5orbits` | structure agent; Verifier 2 for the split bound | structure agent: code-level check with own tests; Verifier 2: the proofs of `reductions/split-bound.md` and that the statement used by the engine is the statement proven; what the theorems leave to the engine it did not check | VS Section 7; `verification2/split-bound-check.md` |
| 5.1 | leaves written while a root runs | structure agent | diff and own runs | VS Section 9 |
| 7 | closing rule "top", closed-node files, foreign node check | structure agent; Verifier 2 for Lemma TB and Proposition TB1 (proofs) | structure agent: source read, own tests, a tamper suite on the checkers, an own complete copy at f = 4740 | VS Section 10; `verification2/shallow-addenda-check.md` |
| 7.2 | pieces of a shard | structure agent only | a reading, with own comparisons on small shards | `structure/v72-pieces-reading.md` |
| 7.3 | idle threads (HP) | structure agent only | a reading, with own comparisons against the version-7 binary on small shards and single roots | `structure/v73-reading.md` |
| tools of run K | `NOPART`, zips with bzip2, `compare_copies.py`, two changes of `close_accept_parts.py` | structure agent only | a reading ("does not block"), with own tests of refusals | `structure/runK-tools-reading.md` |

The engine as a whole has been read by one agent, the structure agent. Verifier 2 read the part that is rule G13: in version 4 line by line; in the other versions it showed by hashes that these lines are unchanged up to 7.3, and it read the three places where the direct-mode function of 7.3 differs from version 4 only as far as G13 is concerned (`verification2/g13-check.md`, Sections 2.4, 5). By instruction of the orchestrator I did not share the source of `d5glue` with the literature agent, so that its engine stays separate; `STATUS.md` row 22 describes the two engines as independently written, neither sharing code with the other or with the outside repository [C].

### 9.4 Where a separately written engine gave the same result, and where none ran

The second engine is the literature agent's `hsearch`. All of this is carried over [C: `STATUS.md` rows 22 to 33; `literature/d5-engine.md`].

- **It ran and agreed:** tau = 4760 with Gamma = 224 (claim C2); the thresholds 4758, 4756, 4754, 4752 and 4746 with Gamma = 589/2 (complete runs, nothing found; 4746 also covers 4748 and 4750); the list at the floor 18803685/3968 = 4738.8319: the same 1,161 orbits as `d5glue`, with the same exact values, largest K_5 = 2351283/496. The last one confirms (MAX), claim C4.
- **It did not run:** at any floor below 4738.8319. In particular nothing separately written stands behind the runs at 2342783/496 (run J) and 18739679/3968 (run K), and `hsearch` has no closing rule. This is the "no second engine at these floors" of caveat (viii) and the "one level-5 engine" of caveat (i).

### 9.5 The options of the real runs and the tests that covered them

| run | options | covered by |
|---|---|---|
| C2, version 3 | `pen=32 directf=8`, Gamma = 224 | the code-level verdict of the structure agent names exactly these options (VS Section 5: "passed for the options `pen=R`, `directf=8`, with `gamma=224` and with `gamma=589/2`") |
| C4, version 5 | `pen=32 directf=8 gamma=589/2`, with and without `listmode`, all defaults | VS Section 7: "passed for `pen=32 directf=8`, `gamma=589/2` and `gamma=224`, threshold mode and `listmode`, with the defaults (G12, G13, G14, order of v5)" |
| C7, version 7 | `pen=32 directf=8 gamma=589/2 listmode topclose closednodes` | VS Section 10; its condition 10.4 (1) for accepting a copy names exactly this option string |
| C5, version 7.3 | the same, plus `tasktimes` in every job and `piece=p/P` in 22 of the 76 jobs; rule (HP) is on by default | no code-level check with own planted tests; read by the structure agent (9.3), and tested against version 7 as caveat (i) says: the control shard, the reference job, 16 roots of run J, and the equality of the record of run J with the part of the record of run K above run J's floor |

What the checking agents say their tests did not reach (their limits, carried over):

- **Roots below the top level.** The structure agent's own planted and two-sided tests exercise roots of the top level 13440 h_4 = 4788 only, because no suitable partition was known under other roots; for the other roots the evidence is the proofs, the comparison of the candidate tables with brute force, the check of G12, and the runs (VS Sections 5.4, 6.4, 7.6). This is "own planted tests below the roots of the top level only" in caveat (viii).
- **G13 beyond three free vectors.** Verifier 2's test against an independent enumeration has nodes with 2 or 3 free vectors; the real runs enter direct mode with 8; nodes with 4 to 8 free vectors are covered only by the structure agent's comparison of the engine with and without G13 at pair roots of level 4788, engine against engine (`verification2/g13-check.md` Sections 3.4, 4, 5). This is in caveat (i).
- **The closing rule at leaf level.** The leaf-by-leaf comparison of the run with the rule against the run without it was made for root 0 at f = 4730 and root 0 of the list of floor 4740; for the other roots the evidence is the source read, the foreign check of every closed node, the planted replay and the runs at floors with known lists (VS Section 10.5).
- **Pieces and (HP) at the size of run K.** Before run K no shard in pieces of a production run had been compared with a plain shard, and no complete run with pieces had gone through all the calls (`structure/v73-reading.md` Section 8; `structure/runK-tools-reading.md` Section 5; `solvers/RUNBOOK-v7.3-K.md` Section 7). In run K itself one shard in pieces, shard 55 (2 pieces), has a plain counterpart, the control job with version 7; the nine other shards in pieces, shard 50 in 4 pieces among them, have none at this tau.
- **Runtime and machine class.** The argument for (HP) uses only the OpenMP rules; the tests used one runtime (libgomp of g++ 13.3) and one class of machines (`structure/v73-reading.md` Section 8).
- **The scripts of the record path.** `reduce_leaves.sh` and `close_accept_parts.py` were read, not code-checked with own tests: caveat (viii), with the two independent guards it names (Verifier 2's own merge; the leaf total of the record against the leaf total of the logs).

### 9.6 What rests on the machines that ran the jobs

The centre never sees a leaf file. For every job it relies on the runner for this: that the files it published were produced from its leaf files by the commands of the runbook, with the binary whose sha256 its meta file states. That covers the leaf digests, the foreign verdicts on closed nodes and leaves, the report of `d5orbits_stream`, and the orbit file. For copy 1 of run K (and both copies of run J) the orbit file itself is published and checked centrally against its manifest; for copy 2 of run K only its sha256 is, apart from three sample files: caveat (ii). The guard is the second copy on another machine: the two copies must agree in every per-root leaf digest (`RERUN IDENTICAL`) and, per job, in the sha256 of the orbit file.

## 10. sha256 of everything cited (recomputed on 18 Nov 2026 from the shared folder)

| file of the shared folder | bytes | sha256 |
|---|---|---|
| `literature/credit-and-review.md` | 44,308 | 2003ac2b0729c4518c83b630e5c7f77543acb6821ed0eae89c85a23400d1ef66 |
| `literature/d5-engine.md` | 68,301 | 62e06028ee2ac5e5420b4716dfd329b4e7a0f7f6cad6cb433f1a8edb22a9c9ab |
| `literature/verification-structure.md` | 20,365 | 309f1fc07d43a43c5f0e08f0c710a54da642d88c18e4af0f64e69e5e67b43852 |
| `literature/yangsong97-levine-hat-bounds-22a8342.zip` | 1,200,932 | 1a8e76f52fc9e1b74569c48fa1ff26b4f1d3f9635ec6ee80342c729badce2be4 |
| `paper/outline.md` | 26,755 | 33e216d8f703c82005e87275f60c529b02d76810944836b0da9e64b136046f67 |
| `reductions/d6-feasibility.md` | 32,744 | 0fbe0ac28bc2be975cdf38eecb037530d39dcb3139ac35db34b67c3397630d26 |
| `reductions/d6-light.md` | 83,830 | 7226b223f0e67d67200375e5326b0999f0966668dc6869db3b3eace4d2212406 |
| `reductions/d6-shallow-addenda.md` | 209,730 | caefa4d41faf33642842980201187998e22c8cbca72e36081f49542492bea9d6 |
| `reductions/split-bound.md` | 37,388 | a4114910c2f649eb760f1798fd09308b018976016a4b0e2b39c6e09ce68195f7 |
| `solvers/README.md` | 127,401 | 412e642e3ae14bd75a7ec4764f85e2662c936969962cfe1ec08d8aadde935462 |
| `solvers/RUNBOOK-v7-J.md` | 19,227 | aeffd7b06b9d5feb484cc323b7dd8c892a0602a7f320ec38e218a63931fbc5d5 |
| `solvers/RUNBOOK-v7.3-K.md` | 46,912 | e1d3e761d3c3c9f1c38753003fc8dc6294fcbfe74adf25368d976de4ac4eb439 |
| `solvers/d5-node-spec.md` | 7,494 | aac54a14acbbeaa56ddd8495a53b0d4c9697ede93e454a862e07bf58f23d9da0 |
| `solvers/lists/d4_list_f4720.zip` | 1,119,012 | 5d88e31d6dea37a8343b25315a476cf367b94c42caa1f88cfdcc3df7b0fd7ba3 |
| `solvers/lists/d4_list_f4740.zip` | 649,616 | f62edcf8950e8e585939a5af2e4c8c6853f985e7285493c51f11dfe586c63f95 |
| `solvers/lists/d5list_tau4740_1_f4740_run1_runner3.zip` | 20,991 | 6851bba9fc23609d6d4160adfd710fd642bf858dd020c048249ba45dd4852348 |
| `solvers/lists/runJ_addon.zip` | 2,298,141 | 5792395955dc2ded8c53a75221dcc3d4c13dd1e9950a71940ea2f71db0fdd1dd |
| `solvers/lists/runK_addon.zip` | 180,823 | d05f06f97952170f1c4997850f8787e56523be520ecb7324184fdaf9d16792bb |
| `solvers/lists/v72_pieces_addon.zip` | 90,056 | 382ead5f92aafdc27aab0564a37df11d58276ae28e728d035544f2880005b90b |
| `solvers/lists/v73_addon.zip` | 79,584 | 30cc4240cd1669cf30bbd40049502faa978e289c2c449e236f8c475e8eec60ee |
| `solvers/runs/d5_tau18739679_3968_f4722_1_g589_2_list_top_ctl_s55.zip` | 720,498 | 66e417eb006861c17a26d93c046dba5f0a54f48890912332f573f502af11f460 |
| `solvers/runs/d5_tau2351283_496_f4740_1_g589_2_v5_runner12.zip` | 2,132,806 | 2c6117b923b1263b244896f94fbe605cf35e884f28f13cd7099e28b7e27e0aec |
| `solvers/runs/d5_tau2351283_496_f4740_1_g589_2_v5_runner13.zip` | 2,125,697 | 7e92cd6ce7c297802e2b16628284eb900aebb912af301cdf0fe3f3796c9da46a |
| `solvers/runs/d5_tau4740_1_f4740_1_g589_2_list_run1_runner3.zip` | 768,372 | 2a37510e8ff337ea5db9d88b0ddbda7f04b2cc31a9c8bd07f528c2bf2c4194c7 |
| `solvers/runs/d5_tau4760_f4750_g224.zip` | 16,833 | 8e13a83b27e6f2328ff3a8fc7b544d9bf1079ab24ded0c91400493cc3d6016c3 |
| `solvers/runs/d5_tau4760_f4750_g224_rerun_runner1.zip` | 16,011 | 19f800ee8c7e562d41022379d3165b6eadb4312409c6957a5cd78cf83c24af6a |
| `solvers/runs/orbitfile_k2_s26.zip` | 540,134 | c44ac2416fc9ff3f1c8cec85bb3b8201f4941c883c54b214ef692789487c6561 |
| `solvers/runs/orbitfile_k2_s58pc0of2.zip` | 319,304 | e1ec2064a167e4bee1bea6cd993200bfc52269476e2f62026994621746dfd153 |
| `solvers/runs/orbitfile_k2_s9.zip` | 831,615 | decd5909c60e1879ab3780f06fe592c508938e32ee322a71f45708afec877c8f |
| `solvers/runs/runJ_recorded_165811.zip` | 3,212,444 | dbd43d93f5951b25e3b0efd33139c1867896d101b1cbba38779ee7aaeaedea9a |
| `solvers/runs/runJ_recorded_checks.zip` | 1,705,671 | 5016b24d2b1d2fc73e252c9d6036de40d1143572c71385e93cfb88d165c269af |
| `solvers/runs/runK_recorded_1107063.zip` | 9,566,233 | 591458e230d9d009a0e4d88ac0d403e507e5dca048971c42dbebff033adbb71e |
| `solvers/solvers-code-v3.zip` | 110,165 | 7de8aea2c79ae10cf21e83a86895b13ce404eb7a75ed0d0a9db6456c9d8946fa |
| `solvers/solvers-code-v4.zip` | 116,195 | 3f824d638e7348af5381f06e966624e7c50d3a73498068bcf890b30cf3f594c2 |
| `solvers/solvers-code-v5.zip` | 185,137 | dcebfe28e50b2303036b806a6eca82b3cb1dfcc73c944eaed3bf31183f5c106c |
| `solvers/solvers-code-v6.2.zip` | 441,219 | 9d8531c1755761da7601f5323213993f8d870a96b4c71e83ae42d92d9aaf51e1 |
| `solvers/solvers-code-v7.zip` | 486,936 | c43e57790d4e39c1e6f5efdb4ef992bf086a93b85ef3f6bc6c23529f06aaccb6 |
| `structure/expected-runK.zip` | 3,084,381 | e63e43e862032575e10c71bae45a368c840876b191768965feb0642f196c9e78 |
| `structure/notes-limits-and-solvers.md` | 11,179 | 42e0cc976f974c50cf9ec243e92e5d6dacae3349d6937cfa24de48b7d1609ffb |
| `structure/pruning-bounds.md` | 35,429 | 86b070bce838dc1c98e204132c11a4deedfdc01a6c9928c34cdc8a5d2ba4c724 |
| `structure/runK-tools-reading.md` | 17,845 | 7c495be9d712aa65241570f6d67f8286ff51cf43015693b4f3ccedcb011d2f2e |
| `structure/v72-pieces-reading.md` | 24,028 | 6d5f82a6c1adea79d18d3bf1a4c2458413636da4aa295924f3b99255ad4ddcfb |
| `structure/v73-reading.md` | 31,295 | 953aff9a7449cd159bd32eee8b9e06c30ff8037d36ffbc82d5efd6c48c6b3170 |
| `structure/verification-reductions.md` | 17,274 | 46126f1620532822157f8d1e8f652881c388ae27b9a87501bd1753dbace6e137 |
| `structure/verification-solvers.md` | 90,190 | 6452b4dfe8312e795876198230f746a78537b7abdb19668601511ebf90245f36 |
| `verification2/g13-check.md` | 26,803 | 4bbc5c615887656db0c225647ebc6455d8c86f2a9e144ec7bc59096802b1bbbc |
| `verification2/overview-audit.md` | 29,429 | abdb089fc62e6f7b062489bd9c5ba26d55d01d0276053cdc71e3cd6b5a87ce30 |
| `verification2/shallow-addenda-check.md` | 13,190 | abaef51408222ab7563bfa137e0cfc76c5d79b6578db6abfe717deb96192c3ef |
| `verification2/split-bound-check.md` | 19,548 | 885fd6b79204e38c5747ddec8d7c241d9bcd0e9184551c4a10030be74ff4149c |

Files inside zips of the shared folder:

| zip | member | bytes | sha256 |
|---|---|---|---|
| `solvers/lists/runJ_addon.zip` | `data/d4_lit_f4723_pairfree.txt` | 1,622,851 | b61099ea855c98e4ceb2a0247543cc175890ae12f02ee24f166534391c8caf45 |
| `solvers/lists/runK_addon.zip` | `data/d4_lit_f4722_pairfree.txt` | 1,627,701 | 89ad833b306bfba4128d81308c64887457b700c5cc12c5c28c339016ca996207 |
| `solvers/lists/v72_pieces_addon.zip` | `src/d5glue.cpp` | 147,876 | 8b971af6f70640b6d00b2485b1a30798f6336c84c369c1a2a387a9aadc78cd7c |
| `solvers/lists/v73_addon.zip` | `src/d5glue.cpp` | 152,424 | 2aad0536a689a9eae4a3ab68cce60c4baf7e219c02db5f6dfb60e5e695a1e368 |
| `solvers/runs/runJ_recorded_165811.zip` | `exceptions5.txt` | 20,407,366 | 5612dc24699c0b947971e47aa78cc598b4d6cd683f8df213e4b28d053de72a53 |
| `solvers/runs/runJ_recorded_165811.zip` | `zips.sha256` | 7,798 | 838aaa03cfdf3a86cf2632eeaedef2a11fef7a00171647e5f52334660744ed57 |
| `solvers/runs/runJ_recorded_165811.zip` | `zips_copy2.sha256` | 7,798 | 0b3bd8a9e2bb5a81b8c6d3e94271dbb27ce0143de6b1a9078e00cda335cbc29e |
| `solvers/runs/runK_recorded_1107063.zip` | `ZIPS.sha256` | 18,944 | d4a02299606193005bf6fce84908a21dce8752c02127ceca63fbf8171cd971cb |
| `solvers/runs/runK_recorded_1107063.zip` | `exceptions5.txt` | 136,126,244 | 44abee9af643d203dc3aca2d004d54f69f2d65e9cffd9936d8f4249c0512a9f2 |
| `solvers/solvers-code-v3.zip` | `solvers-code-v3/data/d4_f4750_orbits.txt` | 106,076 | f7e39288054d1e5809979ad219ec603e344f6bcd87a438b57d7a39b541c97227 |
| `solvers/solvers-code-v3.zip` | `solvers-code-v3/src/d5glue.cpp` | 86,208 | 17125d94c0281682457b0be71f1e38699e33c102f8fd3505e18ed555cf810921 |
| `solvers/solvers-code-v4.zip` | `solvers-code-v4/src/d5glue.cpp` | 94,954 | 374bc5c72ded553f95cae4c7277e83e31de3917e2acc88c998eeb110ffff2a9e |
| `solvers/solvers-code-v5.zip` | `solvers-code-v5/data/d4_f4740_orbits.txt` | 225,230 | 1e793e743c32f005d77e4bd34bed8509b242d0285fbcbe72572c914025c4de40 |
| `solvers/solvers-code-v5.zip` | `solvers-code-v5/src/d5glue.cpp` | 120,224 | 2b1ff5e138dc7d9d7987c353380369386701334cb0f348f0f5f204a64c9895d7 |
| `solvers/solvers-code-v6.2.zip` | `solvers-code-v6.2/src/d5glue.cpp` | 121,516 | 45d08495348e0fdf817e6e2d187af62e5d1e19bf5c3bdaaab38e66a9e59e8d56 |
| `solvers/solvers-code-v7.zip` | `solvers-code-v7/foreign/tb_node_check.cpp` | 5,899 | d5af9bb14f776d85d7d2e3094fa5ad037de931493858d5c3b2b43381571fe1d6 |
| `solvers/solvers-code-v7.zip` | `solvers-code-v7/src/d5glue.cpp` | 143,409 | 24472628fdabe1983e3a05facf00daa84c9ba4ef7553f5b9c976ab9c0400f309 |
| `solvers/solvers-code-v7.zip` | `solvers-code-v7/src/d5orbits_stream.cpp` | 21,847 | d2d72dd21c14751b48d33c20ed209e6cb917e13a6933b941e6db24c18d3879db |

Hashes that are not of files of the shared folder (binaries on the runners; the sorted leaf lines of the list run; digests printed in logs) are given where they are cited, with the tag [LOG] or [M18].

## 11. Where this document is more precise than my older documents, and three observations

Nothing here changes a statement of a published document. For the reading of Appendix C:

1. `solvers/README.md` Section 4 (rule G3) and `solvers/d5-node-spec.md` describe branching on hyperplanes below the pair roots, clamp children and label branching. These parts exist in the program but are not executed in any run of this document (Section 2.9): with `pen=32 directf=8` the tree is root, task, pair-root node, direct mode. The node spec is the "rough first version" written for version 2; where it differs from Section 2 above (Gamma in place of 224 in the node test, direct mode from the pair roots on, G12 to G14, the closing rule), Section 2 describes the runs.
2. The order of the tests at a pair-root node in Section 2.4 is the one of README Section 9 ("Order of the node tests", version 5), completed by the steps that the README describes elsewhere (completed hyperplanes, candidate lists, the deductions of G3).
3. The stop message of the root condition in the source still says `224*OscLB(root)`; the test uses the Gamma of the run (README Section 7, "Wording").
4. README Section 4 ("Self-checks compiled in") and Section 5 (c) name a test of the completeness of the list "on the fly": a hyperplane that is completed as a side effect with a value above the floor must be in the list. The test exists, but with `directf=8` no hyperplane is completed inside `solve` (Section 2.4, step 1), so **it is idle in every run of this document and is no evidence for the lists.** The tests of the list *values* are active: the value of every root and of every placed candidate is recomputed exactly and compared with the list. I found no other document that relies on the idle test; `reductions/proof-overview.md` (link E.1) speaks of the check of the list values, which is right. I leave the README as published and report this to the orchestrator.

Observations of 18 Nov 2026, from the logs and meta files in the shared folder. They are facts about the runs, not new caveats; whether they belong in the paper is the orchestrator's decision.

- **A. Direct-mode nodes with more than 16 blocks.** In each copy of run J and of run K, 40,202 nodes of direct mode had more than 16 blocks, all under root 154 (13440 h_4 = 4767.875). There the program uses the direct bound L4 in place of the penalty bound and, where L4 does not cut, visits all placements of the lowest free vector without G13 (Section 2.5, step 3). This is the documented behaviour since version 4 (README Section 4, end of G13) and the count is in every log (`dnopen`, `directNodesWithoutPenaltyBound`). Verifier 2's check of G13 looked at two logs of run K in which the count is 0 and says so (`verification2/g13-check.md` Section 2.5). The validity of this branch needs only L4, the completeness of the placements and the exact leaf evaluation; I know of no test by another agent aimed at it.
- **B. Machines of run J.** The two copies of run J ran on 82 machines, of which 18 ran shards of both copies; no shard ran twice on the same machine. In run K no machine is in both copies. `STATUS.md` row 42 says "two copies of all 64 shards ... from fleet machines"; the structure agent's condition for accepting a copy of a version-7 run (VS Section 10.4, item 3) speaks of "two copies on disjoint machines".
- **C. `STATUS.md` has changed since the outline was written** (Section 0); the caveats of Section 9.1 are quoted from the state of the file when this document was built.

## 12. The plan of the search and the outside repository [Y] (question of the orchestrator, 18 Nov 2026)

`literature/credit-and-review.md` (sha256 2003ac2b0729c4518c83b630e5c7f77543acb6821ed0eae89c85a23400d1ef66), Section 0 item 4 and Section 1.1, credits the repository `yangsong97/levine-hat-bounds` [Y] with "the plan of its search: the complete list of level-4 partitions above a floor as roots and as caps of a level-5 search" and says that both engines of the workstream follow this plan.

**For `d5glue` the sentence is correct.** In exact terms:

*What `d5glue` takes from the plan of [Y].* I read the README and the paper of [Y] (`paper/paper.md`, Section 5, "A hierarchical search in dimension 5") on 11 Nov 2026, before I wrote the engine, and the orchestrator's first description of the method said the same. The following is in that paper and in `d5glue`:

- the two stages: first the complete list of level-4 partitions above a floor, then a level-5 search that uses it;
- **the root** (my rule G1): a hyperplane of largest value is moved to T_16 and its restriction is made an orbit representative, so the roots are the listed level-4 orbits with value above tau, and every other hyperplane has at most the root value;
- **the list as caps** (my rule G4, with the hyperplane sum of G3): an incomplete hyperplane is bounded by the largest value of a list member that extends its placed labels, and by the floor if none does; a node is cut when the root value plus the caps is at most 31 tau, or when a completed hyperplane exceeds the root; complete partitions are scored exactly;
- the bound "placed part plus 3/4 per unplaced pair" for a hyperplane and for the whole partition (in my units: L4, G6, G8; in [Y] the "partial-exact cap" and the "direct bound");
- the use of the 32 elements that fix every root label and of the lifts of the stabiliser of the root (in `d5glue`: rules G2 and G12);
- the two lemmas already credited to [Y] in that table: the hyperplane average (my L2) and the symmetry group (G_5).

*What is different.* By its paper, [Y] places the 32 labels outside the root one at a time and bounds every hyperplane at every step. `d5glue` does not: it places a whole list member on a second hyperplane (16 labels at once, with all identifications of blocks), normalised as a best hyperplane among the other 30, and then enumerates the last 8 vectors in direct mode. So the list is used a third time, as the set of candidates that are glued in. The list is read as one representative per orbit of pair-free partitions, with candidate tables per frame class, not as the sorted list of all labelled partitions. The symmetries are applied to the pair (second hyperplane, its partition), not as a lex-leader test on labels. Not in the paper of [Y], and in `d5glue` from the version named: the pair-free reduction (a remark of [BFG+], proofs ours), the oscillation term in the hyperplane average (structure agent), the coefficient Gamma and the corrected value K_5 (reductions agent), the bounds OscLB, the root condition, the penalty bound (structure agent), direct mode (version 3); G13 (version 4); the weighted split bound (reductions agent), list mode with the orbit reduction (version 5); the closing rule (lemma of the reductions agent; version 7); pieces and (HP) (versions 7.2, 7.3). Not taken from [Y]: its frame bound, envelope and coupled bounds are not in `d5glue`.

*Code and data.* **No code of [Y] is in any program of mine, and no file of [Y] is read by any run behind a listed bound.**

- Code. I unpacked the snapshot `literature/yangsong97-levine-hat-bounds-22a8342.zip` once and read two text files of it, `README.md` and `paper/paper.md`; I did not open its programs. [M18: a scan of my own session transcript for every tool call that names the snapshot finds the unpacking, the file listing and these two reads, nothing else.] No file of the snapshot (468 files) has the sha256 of a file of the packages `solvers-code-v3`, `-v5`, `-v7` or of the add-ons of runs J and K, and no file of these packages contains the name of the repository; the README in them speaks of "the audited repo" for the two comparisons named below [M18].
- Data read by the runs. The level-4 lists: for C2 and C4 the builds of my own `d4search` (floors 4750 and 4740); for runs J and K the files `d4_lit_f4723_pairfree.txt` and `d4_lit_f4722_pairfree.txt`, which are cuts of the literature agent's list of floor 4720 and are byte-identical to the cuts of my own build at floor 4720 (Sections 8.3, 8.4). Whether the literature agent's list builder uses anything of [Y] is for it to say (its Section 4.3); my builder does not. My list builder follows, with own code, the method of [Y] for level 4 as the literature summary describes it (roots up to symmetry, frame bound with the prefix maxima of the level-3 table), which that table already credits to [Y]; it also uses the coupled form of the average inequality, which [Y] states for level 5.
- Data of [Y] in tests only: its 8-block partition of value 1401/3968 is one of the 32 planted partitions of my test file `data/plant_d5.txt` and the example of `eval=`; and the numbers of orbits and labelled partitions per level of its list above 4760 (291 orbits, 23,848,160 labelled partitions) were compared with my list of that floor. Neither enters a run behind a bound.
