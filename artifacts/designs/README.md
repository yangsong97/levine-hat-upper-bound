# designs/ : hint designs for the upper bound on V_2 (Levine hat game)

Owner: designs agent. Version 4, 2026-11-12. Changes since the first table are listed in section 9; version 3 added the test verdicts (section 8); version 4 completes the Hadamard-28 scan and U_24 and adds the K search at d=5 (section 8.1).

**Standing warning.** `L(design)` is the value of the best partition found for that design, evaluated exactly (integers, exact fraction). It is a *lower limit* on `Value(design)`, i.e. on the best bound that design could ever prove. It is never an upper bound on V_2.

Every statement below sits under one of three headings: **Established** (exact computation on explicit objects, or proof), **Observed** (pattern in heuristic L values), **Not found / scope** (negative results and exactly what was searched).

## 1. Summary

- The design search found nothing cheap that beats the affine family. No design with fewer than 62 columns and L < 17/48 was found (scope in section 5).
- Established: a hint design whose row distribution has denominator N <= 20 cannot have value below 17/48, whatever its columns and weights. For N = 22 and N = 24 the computation does not exclude it.
- Established: all 2880 Hadamard designs of order 24 (46 columns) have value >= 261/736 > 17/48, and all 27,272 Hadamard designs of order 28 (54 columns) have value >= 17/48.
- Observed: v(N) = Value(U_N) is about 7/20 + 0.09/N; the affine family has 7/20 + 0.1/N with only 2N-2 columns. Richer columns on the same rows gain about 10% of the excess and cost orders of magnitude in columns.
- Tests of the blindness, singleton-row and block-count conjectures on the affine designs: none refuted (section 8, `designs/tests/REPORT.md`).

## 2. Definitions and file formats

A design is `(M, w, p)`: an m x n 0/1 matrix, positive integer column weights w (omega = w/W) and row weights p (rho = p/sum p), every column having rho-mass of ones exactly 1/2. For a partition P of the columns into k blocks

    F(P) = sum over the 2^k subsets S of blocks of  max_r  sum_{c in a block of S} w_c M[r][c],
    Value(P) = F(P) / (2^k W),      Value(design) = max_P Value(P).

U_N = all C(N, N/2) balanced columns of length N, uniform weights; v(N) = Value(U_N).
Affine d: columns (a,b), a in F_2^d nonzero, b in F_2; column index 2(a-1)+b; rows x; entry a.x + b; N = 2^d rows, n = 2N-2 columns.
Design files `*.txt`: comment lines `#`; `m n`; n column weights; m row weights; m rows of 0/1. The loader refuses unbalanced columns unless `--nobalance` is given (used only for the row-restricted test matrices of section 8, which are not hint designs).

## 3. Established

### 3.1 Proofs (confirmed correct by the reductions agent, which also proved extensions; see `reductions/`)

Notation: `V(M, omega; P) = E max_r sum_{c in U} omega_c M[r][c]`, U = union of kept blocks.

**Lemma A0 (zero-weight columns).** If omega vanishes outside C', then Value(M, omega) = Value(M|C', omega|C'). *Proof.* Non-empty traces on C' of the blocks of a partition P are distinct blocks of P, hence kept independently with probability 1/2, and the objective depends only on the kept columns of C'. Conversely every partition of C' extends. QED

**Lemma A (mixtures).** Value(M, sum_i lambda_i omega^i) <= sum_i lambda_i Value(M, omega^i). *Proof.* For a fixed partition P and kept set U, and every row r: sum_{c in U} (sum_i lambda_i omega^i_c) M[r][c] <= sum_i lambda_i max_{r'} sum_{c in U} omega^i_c M[r'][c]. Maximise over r, take expectations, then maximise over P. QED

**Lemma B.** (i) Row permutations do not change the value. (ii) Merging duplicate columns (adding weights) does not increase it, because a partition of the merged design is a partition of the original one.

**Proposition 1.** For any multiset C of balanced columns of length m and any distribution omega on C: v(m) <= Value(C, omega). *Proof.* By B(ii) and A0 regard omega as a distribution omega' on the columns of U_m with Value(U_m, omega') <= Value(C, omega). For a row permutation s let omega^s(c) = omega'(c o s); by B(i) Value(U_m, omega^s) = Value(U_m, omega'). The average over S_m is uniform (S_m is transitive on balanced columns). Apply Lemma A. QED

**Proposition 2.** If the row distribution is p_r/N with positive integers p_r summing to N, then N is even and Value(M, omega) >= v(N). *Proof.* Repeat row r p_r times; the columns become balanced columns of length N and no max over rows changes. Apply Proposition 1. QED (A balancing rho, if one exists, can be taken rational.)

**Corollary 3.** v(8) = 81/224. Upper bound: Proposition 1 with the affine d=3 design (exact value 81/224, Buhler et al.; reproduced by `src/exact.cpp` with its 3920 optimal partitions). Lower bound: explicit 5-block partition of U_8 in `partitions/allbalanced_m8.json`.

**Corollary 4.** v(kN) <= v(N). **Corollary 5.** omega -> Value(M, omega) is convex, so optimal weights can be taken constant on orbits of any group of row permutations preserving the column set.

### 3.2 Lower limits on v(N), hence on every design with row denominator N

For A's strategy r (kept pattern of k blocks -> row) put h_j[row] = #{S containing j : r(S) = row}. B's best response puts column c in the block maximising <c, h_j>, so v(N) >= G(r)/(2^k C(N,N/2)) with G(r) = sum over balanced c of max_j <c, h_j>, an exact integer computed by `src/ubal.cpp` (meet in the middle over the two halves of the rows). The strategies are in `ubal_strategies.zip`; each entry was recomputed from its file.

| N | columns of U_N | blocks k | L(U_N) | decimal | (L - 7/20) N | vs 17/48 = 0.3541667 |
|---|---|---|---|---|---|---|
| 2 | 2 | 2 | 3/8 | 0.3750000 | 0.0500 | above |
| 4 | 6 | 3 | 3/8 | 0.3750000 | 0.1000 | above |
| 6 | 20 | 4 | 117/320 | 0.3656250 | 0.0938 | above |
| 8 | 70 | 5 | 81/224 (= v(8), exact) | 0.3616071 | 0.0929 | above |
| 10 | 252 | 6 | 1931/5376 | 0.3591890 | 0.0919 | above |
| 12 | 924 | 7 | 1007/2816 | 0.3575994 | 0.0912 | above |
| 14 | 3432 | 7 | 6023/16896 | 0.3564749 | 0.0906 | above |
| 16 | 12870 | 7 | 8137/22880 | 0.3556381 | 0.0902 | above |
| 18 | 48620 | 7 | 5021/14144 | 0.3549915 | 0.0898 | above |
| 20 | 184756 | 6 | 14653/41344 | 0.3544166 | 0.0883 | above |
| 22 | 705432 | 6 | 337/952 | 0.3539916 | 0.0878 | below |
| 24 | 2704156 | 7 | 1082/3059 | 0.3537104 | 0.0890 | below |

**Consequence (established, given Propositions 1 and 2).** A hint design whose row distribution has denominator N <= 20 has value >= 17/48. For N = 22 and N = 24 the best strategies found give 0.35399 and 0.35371, both below 17/48, so this computation does not exclude N = 22 or 24. (The N = 20 and 22 entries come from 6 blocks; the 7- and 8-block runs there ended lower, so those two entries are probably a little low. That can only strengthen the exclusion for N = 20. At N = 24 the runs with 4, 5, 6 blocks give 453/1288, 1821/5152, 34617/97888; 8 blocks was not run.)

### 3.3 Hadamard-type designs (N-1 columns of a normalised Hadamard matrix and their complements)

- Order 24, complete: 60 matrices x (H, H^T) x 24 normalising rows = 2880 designs (24 x 46). Every L is one of 261/736 = 0.354620, 525/1472 = 0.356658, 265/736 = 0.360054. So every Hadamard-24 design has value >= 261/736 > 17/48.
- Order 28, complete: 487 matrices x (H, H^T) x 28 normalising rows = 27,272 designs (28 x 54). L is 17/48 (24,966 designs), 613/1728 (17), 617/1728 (2,190) or 311/864 (99). So every Hadamard-28 design has value >= 17/48 and none can beat the current bound. Search effort: 6,326 designs with 150,000 iterations x 4 restarts, the other 20,946 with 100,000 x 2 (fast mode). The fast mode left 8 designs below 17/48 (607/1728 or 1223/3456); re-run with 2,000,000 x 16 they all reach 17/48 or more (`scan_hadamard_28_recheck.jsonl` in `hadamard_scans.zip`). The counts above 17/48 are therefore lower limits: a design recorded at 17/48 by the fast mode may have a larger value.
- Order 16: the four non-Sylvester classes give 173/480 or 57/160 depending on the normalising row; none below 57/160 (160 designs, short runs).
- Order 20: all three classes: lowest L 27/76, highest 219/608 (120 designs, short runs; long runs on Paley give 219/608).

### 3.4 Affine family: explicit recursive partitions

`build_recursive.py.md`, partitions in `partitions/affine_recursive_d3..d9.json`. Main rows 0, 2^(d-1), 2^(d-2); the six non-monochromatic patterns on them form three blocks; the monochromatic columns carry the d-2 partition on fresh blocks. Exact values: 81/224, 57/160, 1401/3968, 45/128, 22809/65024, 897/2560, 366489/1046528 for d = 3..9, i.e. 7/20 + 1/(10N) - [d odd]/(10 N n). The structure agent has proven this for all d (lifting theorem, `structure/`); these files are an independent numerical confirmation for d <= 9. They are lower limits on Value(affine d); optimality is known for d = 3 (exhaustive) and claimed for d = 4.

### 3.5 Other exact facts

- Value(affine d=3) = 81/224 with 3920 optimal partitions (2016, 560, 1344 with 4, 5, 6 blocks). File `partitions/affine_d3_all_3920_optimal.zip`.
- Exact maximum over blind partitions (section 8): 81/224 at d=3 (56 optimal blind partitions for a fixed row triple), 57/160 at d=4 (1792 for a fixed triple).
- Of the 3920 optimal partitions at d=3 exactly 784 are blind for some row triple; 3136 are blind for no triple.
- Exact value of affine d=3 restricted to rows 0, e_1, e_2, e_3: 81/224.

## 4. Observed (heuristic L values; lower limits only)

- **U_N law.** (L(U_N) - 7/20) N decreases slowly from 0.094 (N=6) to about 0.088 (N=22). The affine family has 0.1 (d even) or slightly less (d odd).
- **v(16) < 57/160 is likely.** The best strategies found for U_16 give 0.355449, 0.355594, 0.355638 with 5, 6, 7 blocks, each from 8 of 8 restarts. One of the optimal 5-block A-strategies of affine d=4, answered by B's best response on all of U_16, gives exactly the 5-block value 1109/3120. An upper bound on v(16) below 57/160 would need an exact solve of some design on 16 rows; none is available.
- **S(5,6,12).** The 132 hexads (12 x 132) have L = 1007/2816 = L(U_12). Consistent with the hexads being optimal for 12 rows, as the 14 planes of S(3,4,8) are for 8 rows.
- **Hadamard pattern.** The lowest L among Hadamard designs of order N is 9(5N-4)/(128(N-1)) = 45/128 + 9/(128(N-1)) for N = 4, 8, 16, 20, 24, 28, and it is the only value found for Paley N = 32, 36, 40, 44 (351/992, 99/280, 147/416, 243/688; 12 restarts and 3 normalising rows each). It equals "three main rows plus a residual game worth 3/8". Several designs are strictly above it (Paley 12: 127/352, Paley 20: 219/608, Paley 24: 525/1472). For N >= 32 Sylvester is lower: its residual game is the affine d-2 design. The Paley values for N >= 32 may be under-reported; that would only make them worse.
- **Affine d=7.** Eight random-start annealing runs (4M steps each) all end at 22809/65024 with 8 to 10 blocks; nothing above the recursive value. The recursive d=7 partition is a local optimum under all single-column moves and swaps.

## 5. Not found, and what was searched

- **No design with fewer than 62 columns and L < 17/48.** Basis: section 3.2 (needs N >= 22), section 3.3 (Hadamard 24 and Hadamard 28 excluded, complete scans), and the heuristic argument that fewer than 2(N-1) columns cannot work: a complement-closed 2-design with block size N/2 has at least 2(N-1) blocks, and every non-2-design tried is much worse. Not searched: designs with fewer than 2(N-1) columns on N = 22..32 rows directly; N = 22, 26, 30 (no Hadamard matrix); U_N for N >= 26.
- **Column subsets of affine d=4** (L values): minus one complementary pair (n=28) 81/224; minus one column (n=29) 85/232; greedy deletion of pairs passes 0.3678, 0.3672, 0.3665, 0.3656, 0.3646, 0.3633 and returns to 81/224 at n=14.
- **Not closed under complement** (d=4): linear functions only 1501/3840 = 0.3909; one random column per pair 0.44 to 0.48 (3 samples).
- **Non-uniform rows:** 24 weight vectors with all balanced subsets as columns and uniform column weights: every L >= 0.3657, most 3/8. Small sample.
- **Sparse weights on U_N by the designer's LP** (`src/designer_lp.py`: minimise over column weights the maximum over a growing pool of strategies). N=8: converges to 0.361607 with a 14-column support (an image of affine d=3). N=6: needs all 20 columns. N=10: LP lower bound 0.35908, supports of 240 to 250 of the 252 columns; with 54 columns the iterates are at 0.373, with 124 columns at 0.360. N=12: LP bound 0.35753, supports above 400 columns. The LP iterates were not optimised for sparsity.
- **Sylvester versus other Hadamard matrices:** exhaustive at order 16 (5 classes); at order 32 a single comparison (Paley).

## 6. Table of designs

| Design | m x n | L | decimal | exact value | group | proof difficulty |
|---|---|---|---|---|---|---|
| affine d=3 | 8 x 14 | 81/224 | 0.361607 | 81/224 | AGL(3,2) x 2 | done |
| U_6 | 6 x 20 | 117/320 | 0.365625 | unknown | S_6 x 2 | small; my exact solver did not finish in 10 minutes |
| Paley 12 | 12 x 22 | 127/352 | 0.360795 | unknown | contains PSL(2,11) | small |
| affine d=4 | 16 x 30 | 57/160 | 0.356250 | 57/160 (claimed) | AGL(4,2) x 2 | claimed done |
| Paley 20 | 20 x 38 | 219/608 | 0.360197 | unknown | contains PSL(2,19) | pointless |
| Paley 24 | 24 x 46 | 525/1472 | 0.356658 | unknown | contains PSL(2,23) | pointless |
| best Hadamard 24 | 24 x 46 | 261/736 | 0.354620 | unknown | varies | cannot beat 17/48 |
| Paley II 28 | 28 x 54 | 17/48 | 0.354167 | unknown | not computed | cannot beat 17/48 |
| any Hadamard 28 | 28 x 54 | 17/48 or more | >= 0.354167 | unknown | varies | cannot beat 17/48 |
| affine d=5 | 32 x 62 | 1401/3968 | 0.353075 | in [1401/3968, 17/48] (claimed) | AGL(5,2) x 2 | solvers' target |
| Paley 32 | 32 x 62 | 351/992 | 0.353831 | unknown | contains PSL(2,31) | dominated by affine d=5 |
| Paley II 36, tpal 40, Paley 44 | 36 x 70, 40 x 78, 44 x 86 | 99/280, 147/416, 243/688 | 0.353571, 0.353365, 0.353198 | unknown | | dominated by affine d=5 |
| hexads S(5,6,12) | 12 x 132 | 1007/2816 | 0.357599 | unknown | M_12 | large |
| affine d=6 | 64 x 126 | 45/128 | 0.351563 | unknown | AGL(6,2) x 2 | out of reach now |
| affine d=7, 8, 9 | 128 x 254, 256 x 510, 512 x 1022 | 22809/65024, 897/2560, 366489/1046528 | 0.350778, 0.350391, 0.350195 | unknown | AGL(d,2) x 2 | out of reach |

## 7. Tools (`code.zip`)

`src/common.hpp` (loader, exact Gray-code evaluation), `src/anneal.cpp` (primal annealer over partitions; `--groups` forces sets of columns into one block; `--kbonus` breaks ties on the number of blocks), `src/dual.cpp` (annealing over A's strategies with B's exact best response), `src/exact.cpp` (exact maximum over all partitions, Russian-doll bounds, `--paircut`, `--count`, `--groups`), `src/ubal.cpp` (U_N), `src/designer_lp.py`, `src/scan_hadamard.py`, `src/build_recursive.py`, `src/tests_abc.py`, `src/tests_attack.py`, `src/make_tests_report.py`. The annealer also has `--freeze` (keep given columns in their blocks). Added in version 4: `src/recheck_hadamard.py` (long re-run of the designs a scan left below a threshold), `src/kanneal.cpp` with `src/make_kstarts.py`, `src/make_kstarts_band.py`, `src/run_ksearch.sh`, `src/run_ksearch2.sh`, `src/analyze_ksearch.py`, `src/make_ksearch_report.py` (section 8.1). `make` builds `anneal dual exact ubal kanneal`; `kanneal` needs AVX-512.
Reliability: on the affine designs nearly every restart reaches the best known value. On less symmetric designs single restarts often stop lower, so quick scans can under-report L (they remain valid lower limits).

## 8. Tests of conjectures on the affine designs

Full report: `designs/tests/REPORT.md` (generated from `designs/tests/results.jsonl`; logs in `designs/tests/logs.zip`). Verdicts:

- **(a) Blindness** (maximum over blind partitions = maximum over all): **survived**. Exact at d = 3 and 4. At d = 5, 6, 7 no partition above the recursive value in 801, 177 and 81 unrestricted restarts (plus earlier runs), and a targeted attack at d=5 from non-blind starting points (the 14 non-blind d=4 orbits of level 4774, the three non-blind classes of d=3 optima, lifted or embedded) found nothing: non-blind starting structures extend to at most 699/1984, blind ones to exactly 1401/3968. All 973 distinct top-value end points of 1500 short runs are blind; every lower end point is non-blind. At d=3, however, 3136 of the 3920 optima are blind for no row triple, so "every optimum is blind" is false there.
- **(b) Singleton rows** (A restricted to rows 0, e_1..e_d): **survived**. Exact at d = 3 and 4; at d = 5 and 6 the restricted search reaches exactly the recursive value.
- **(c) Block counts:** the smallest number of blocks at the best value is d+1 (exact at d = 3, 4; search at d = 5, 6, 7). The largest is 6 at d = 3 and 4 (exact); at d = 5, 6, 7 the largest found is 9, 9, 12, the lifting count with a six-block residual.
- The exact solve of the blind class at d=5 with this agent's solver did not finish within its 100-minute cap and was not extended; the blind maximum is known from the structure agent's Theorem 4.

### 8.1 K maximisation at d=5 (for the reductions agent's d=6 feasibility argument)

Full report: `designs/tests/K-search.md`; machine-readable `designs/tests/K-search.json`; all end points in `designs/tests/K-search-data.zip`. The quantity is K_D(Q) = 13440 H_5(Q) - ((Gamma_D - 224)/31) omega_5(Q) over pair-free partitions Q of the 62 labels of affine d=5, with omega_5(Q) = E_U min over the 31 hyperplanes W of osc_W(U); Gamma = 832/3 for D = 6 and 589/2 for D = 10. Every K is the exact value of an explicit partition, so the best one is a lower limit on max K; none of this is a bound on V_2.

- **Established:** the best K found is 14225/3 = 4741.6667 (D = 6) and 2351283/496 = 4740.4899 (D = 10), both at H_5 = 1401/3968 with omega_5 = 17/8. These equal the values of the structure agent's blind lifts. 1484 distinct partitions attain them, and each one is a local maximum of K_6 and K_10 for moves of up to two labels (81,336,496 neighbours compared in exact integers, none larger).
- **Not found:** no pair-free partition above either value in 22,116 annealing runs with at most 14 blocks: random starts, the 30 partitions of `partitions/affine_d5.json`, the structure agent's 4897 representatives and 392 family-B partitions, 589 lower-level starts, runs with larger weights on omega_5, and a search confined to 13440 H_5 >= 4742.78 that minimises omega_5. A search, not a proof.
- **Observed:** no end point has H_5 above 1401/3968; at that level omega_5 is never below 17/8 (values seen: 17/8, 137/64, 35/16, 281/128, 75/32, 77/32, 39/16). Lower levels have smaller omega_5 but lose far more in H_5: 13440 H_5 = 4743.63 with omega_5 = 135/64, 4741.94 with 2, 4735.16 with 7/4, 4728.39 with 25/16. Since omega_5 >= 0, only partitions with 13440 H_5 above 4741.67 (D = 6) or 4740.49 (D = 10) can beat the values found. K is linear in the weight on omega_5, and among all 28,024 partitions evaluated (11,425 distinct ones at the top level) the top-level partitions with omega_5 = 17/8 are the best for every weight from 0 to 840/31, i.e. for every Gamma up to 1064; so the same conclusion holds for every D >= 6 (D = 7: 1806235/381 = 4740.7743).

## 9. Changes since version 1

- U_12: 1007/2816 (was 84587/236544). U_10: 1931/5376. Added N = 14..22.
- Hadamard 20 and 24 values corrected upward (first quick runs under-reported); complete scan of order 24; partial scan of order 28.
- Added: recursive affine partitions, Paley 32 to 44, hexads, weighted rows, designer's LP, N <= 20 exclusion.
- Removed the "next steps" list: the design search is closed.
- Version 4: Hadamard 28 scan completed (nothing below 17/48); U_24 added (0.35371, not excluded); K search at d=5 added (section 8.1).

## 10. Tests for the level-6 argument (files under `designs/tests/`)

These are checks of other agents' statements with my own programs, and the certificates I was asked to produce. Each report states what is exact, what is a sample and what is a search.

| file | content |
|---|---|
| `structure-theorem-tests.md`, `structure-theorem-data.zip` | (L1) to (L3) on the lists of 1,161 / 4,605 / 37,935 orbits; the 384 class-only nodes of type B (Proposition R3) and the 128 twisted nodes (R4) closed at 4725 one by one; rule (R) on all 19,255,274 two-member nodes of the 1,161 roots; trichotomy exhaustion; local searches |
| `non-top-blind-orbits-K4729.zip` | 3,422 orbits of pair-free level-5 partitions that are not top-blind, $K_5>4729$ (the 654 above 4730 complete under moves; the structure agent's family B\* has 4,153 on these two levels, all reached by my closure) |
| `third-kind-K4725.zip` | 1,637 orbits that are neither top-blind nor $\bar Q$-blind, $K_5$ from 4725.95 to 4726.66 (a sample) |
| `universal-node-trees-v1.zip`, `universal-node-trees-v2.zip` | certificates (free-direction trees with direct-bound leaves) at 4725 for the 14 pair class nodes, $N_3$ and the 5 UV class nodes; generator, two checkers, README with the rules as checked |
| `exception-tests.md` (version 3), `exception-tests-data.zip` | the report for all of the above after the structure-theorem tests: exception orbits, closures, $\bar Q$ test, nodes U and V of the 654 orbits (own derivation, closure at 4725), class nodes at 4725 and at lower thresholds, the kind-D class nodes with rule (R), the 19,100 pair nodes (complete in version 3: all 19,100 closed at 4725, each separately; node-by-node file inside the data zip), the list of 49,365 orbits |
| `kindD-sample-certificate.zip` | rule (L) for the kind-D class nodes: the 1,013 required children of the 178 class nodes, generator of the list, four sample trees (verified by Verifier 2) |
| `kindD-ruleR.zip` | the 38 children that (D), (F) alone do not close, closed at 4725 with (D), (F), (R): generator `nclose` with rule (R) (record `RULER`), checker `treecheck2`, table with byte counts and sha256 of the 38 certificate streams, six small trees, test vectors and tamper controls |
| `lower-threshold-data.zip` | raw measurements of `designs/lower-threshold-table.md` |
| `theoremE-trees-final.zip` (interim version: `theoremE-trees.zip`, same roots, sources and tree files) | trees at 4725 for the 80 class nodes of Theorem E of the structure agent (104 roots; rules (F) and (D) only): 72 small trees as files, 32 large ones as streams by pipe with byte counts and sha256, table of all roots, generator, two checkers. Second check by Verifier 2 reported done by the orchestrator |
| `level7-plateau-trees.zip`, `level7-plateau-NA-393693857_83328.zip`, `level7-plateau-NA-14061085_2976.zip` | level 7, stage B: the plateau nodes $N_A$, $N_B$ at the thresholds $\frac{393693857}{83328}$ (primary) and $\frac{14061085}{2976}$ with rule (P) (record RULEP of `reductions/rule-P-record.md`): generator, checker `treecheck2p` with its tests, table, RULEP entries, streams. Verified by Verifier 2 with its own checker according to the orchestrator |
| `level7-D-children.zip` | level 7: the 1,013 children of the kind-D class nodes at $\frac{12700267}{2688}$ with rules (F), (D), (P), no (R): manifest of all roots (bytes and sha256 of each stream, counts, verdict of `treecheck2p`), child lists, generator, checker, one command per root. Verified by Verifier 2 (own checker) and by the reductions agent (third check) according to the orchestrator |
| `level7-next-floor-sizing.zip` | exploration, not checked: sizing of all six class-node families (TT plateau 2, UV 5, pair classes 14, D children 1,013, E roots 104, F roots 168) at the thresholds for the level-5 floor $\frac{585615}{124}$ (table of `structure/theorem-F.md`, Section 6): one line per root with state, counts, largest bound, bytes and sha256 of the stream; the new root list `children_F.txt` of Theorem F; drivers; a sample of 35 roots put through `treecheck2p`. All 1,306 roots close [measured]; the streams were not stored |
| `ladder-runner-packet.zip` | preparation, not a result: packet for a certified build of the ladder at the floor $\frac{585615}{124}$ on many machines (24 parts; generator piped into `treecheck2p` and, through the same `tee`, into Verifier 2's checker packet `verification2/ladder-check-packet.zip`; expected bytes and sha256 per stream from the sizing run; set-up with self-test; one command per part). Runbook: `designs/ladder-runner-packet.md`. Results of runners: `tests/ladder-results/` (24 parts, all in); how they were read: `ladder-collection.zip`; result page: `designs/ladder-certified-build.md` (all 1,306 roots valid for both checkers and equal to the sizing run; computed, to be judged by Verifier 2 from its own records) |
| `d6-hard-nodes.txt`, `d6-hard-nodes-certificates.zip` | earlier: nodes of the old route that the direct bound leaves open, with certificates |

Two notes at the top level of `designs/` belong to these tests: `kindD-tree-rules.md` (rule (L) for free labels, the format of the child lists, and in Section 7 rule (R), the plateau node and the table of the 38 children) and `lower-threshold-table.md` (down to which $\tau$ the 20 class nodes and a sample of 50 kind-D children close; which nodes hold the threshold at exactly 4725). Two more: `theoremE-trees.md` (the Theorem E trees: roots, table of the 80 nodes, the 32 streams with sha256 and resources) `level7-plateau-trees.md` (the four plateau trees with rule (P), the exempt leaf, generator and checker) `level7-D-children.md` (the statement per root, what is computed and what is proven, the options of the generator) and `level7-next-floor-sizing.md` (the sizing ladder at the next floor: per family and per list, compared with the higher thresholds, the sample that was checked, the cost of a certified build; a measurement, not a certificate).

Sizing for a further rung ($f'=\frac{292755}{62}$ or $4722$), exploration only, nothing certified: `frame-sizing.md` (the 1,306 existing roots at the lower thresholds; the new kind "frame": the top-blind, $\bar Q$ and D nodes of the nine patterns and the 45 pattern-with-pattern lists $R_iR_j$ of the structure agent; which forms were dropped and why; one table for the whole tree side in Section 16; additions in Section 17), `tests/frame-sizing-data.zip` (programs, job lists, result tables, logs; no stream) and `rr-rootlists.zip` (root lists of 241 roots in the place of two nodes of the list $R_5R_5$ that the present programs do not close, with a cover check that uses no bound and its controls).

- Version 6: Section 10 added.
- Version 7: Section 10 extended (kind D, rule (R), lower thresholds).
- Version 8: Section 10 extended (Theorem E trees at 4725, level-7 plateau trees with rule (P)).
- Version 9: Section 10 extended (level-7 D children at $\frac{12700267}{2688}$; sizing ladder at the floor $\frac{585615}{124}$, exploration).
- Version 10: sizing for a further rung added (`frame-sizing.md`, `tests/frame-sizing-data.zip`, `rr-rootlists.zip`; exploration only).
- Version 11: batch runner for a build of that rung added (`batch-runner.zip`, `batch-runner-note.md`, `tests/batch-runner-tests.zip`; a tool and its tests on one machine, nothing built, nothing certified).

Batch runner (preparation, not a result): `batch-runner.zip` runs the unchanged generator and checker 1 and, only through Verifier 2's batch driver as published, checker 2, in batches with one bookkeeping for all parts of the rung at $f'=\frac{292755}{62}$ (plan, lane, worker with resume, collection); `batch-runner-note.md` says what it does, how failures are handled, what is stored where, what was tested (38 tests with negative controls; real batches of the full plan with a kill and a resume; the top-blind node $R_7T$ as a single root) and what was not (no other machine, no fleet, no build; the 1,306 existing roots only with a stand-in for Verifier 2's roots file, which does not exist yet); `tests/batch-runner-tests.zip` is the record of those tests.
