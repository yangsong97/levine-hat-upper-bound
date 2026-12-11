# Tests of the level-5 lists against (CERT$_f$)

Checker: Verifier 2. Everything reported as computed is exact (integers and rationals). Code and logs: `verification2/list-tests-code.zip`. Version 3 of this report: a seventh list (floor $\frac{9395193}{1984}$, 49,365 orbits) in its own section at the end; the text on lists 1 to 6 is unchanged from version 2.

## What these tests can and cannot show

(CERT$_f$) says: every pair-free level-5 partition with $K_5>f$ is $G_5$-equivalent to an element of the list ($K_5=13440H_5-\frac{141}{62}\omega_5$). The tests below try to **refute** this for a given list. They cannot prove it. Completeness rests on the level-5 engine in list mode, on its code check and on the $d=4$ input list.

- **Test (b), restrictions.** Every hyperplane restriction with $K_5>f$ of the known good level-6 partitions must be equivalent to a list element. Input: my 330 planted level-6 partitions (`verification2/planted-level6.zip`: the 33 optima, group images, perturbations).
- **Test (a), neighbours.** For every list element, every pair-free partition obtained by moving one label to another block or to a new block, or by exchanging the blocks of two labels, and having $K_5>f$, must be equivalent to a list element.
- **File checks.** Every value in the file recomputed; the list elements pairwise inequivalent; stabiliser orders recounted.
- **Family A.** The list is compared with the predicted family-A orbits above the same floor (`reductions/familyA-K5-table.zip`).
- **Leaves.** Every distinct complete partition written by the list run (leaf lines of the run) must be equivalent to a list line, and every list line must be hit.

## Method (independent of the engine and of its orbit program)

- Values: my evaluator `ev.cpp` (from the definitions) and, for the neighbour scan, `nbr5.cpp` (integers; its output is compared with `ev` on every reported neighbour).
- Equivalence: my own search `equiv5.cpp` over $G_5=\{(a,b)\mapsto(Na,\ b+u\cdot a+s)\}$ (order 639,959,040). For two partitions it returns an explicit group element or "none". **Every "equivalent" verdict is confirmed by applying the group element in separate Python code and comparing the two set partitions.** A "none" verdict rests on the search being exhaustive.
- To find candidates, partitions are first sorted by a $G_5$-invariant key: number of blocks, exact $H_5$, exact $\omega_5$, block sizes, and the multiset of the 31 hyperplane triples (blocks, $H_4$, $\omega_4$). A partition whose key occurs nowhere in the list is not equivalent to any list element.
- The solvers' `d5orbits` is used only as a cross-check at the end. Its canonical forms give the same answers in every case below.

## The lists

Each file is `orbits5.txt` of the named zip under `solvers/lists/`.

| | list 1 | list 2 | list 3 | list 4 | list 5 | list 6 |
|---|---|---|---|---|---|---|
| floor $f$ | $\frac{47397}{10}$ | $\frac{18803685}{3968}$ | 4740 | 4738 | $\frac{9399775}{1984}$ | $\frac{18945}4$ |
| zip | `d5list_tau47397_10_run1_runner11` | `d5list_tau18803685_3968_run1_runner3` | `d5list_tau4740_1_f4740_run1_runner3` | `d5list_tau4738_1_run1_runner12` | `d5list_tau9399775_1984_run2_runner2` (run 1 of runner 13: identical file) | `d5list_tau18945_4_run2_runner5` (run 1 of runner 14: identical file) |
| sha256 | `8cb54f0d...d6f8` | `7be170e9...17dc` | `92275c56...1548` | `a56f45ea...11a1` | `0b069b6e...62fa` | `33f896ab...2736` |
| lines, all distinct, all pair-free | 1,161 | 1,161 | 962 | 4,605 | 4,605 | 37,935 |
| values in the file against my exact $H_5$, $\omega_5$, blocks: mismatches | 0 | 0 | 0 | 0 | 0 | 0 |
| elements with $K_5\le f$ | 0 | 0 | 0 | 0 | 0 | 0 |
| $\max K_5$ | $\frac{2351283}{496}$ | $\frac{2351283}{496}$ | $\frac{2351283}{496}$ | $\frac{2351283}{496}$ | $\frac{2351283}{496}$ | $\frac{2351283}{496}$ |
| $\min K_5$ | $\frac{4701861}{992}$ | $\frac{4701861}{992}$ | $\frac{4702143}{992}$ | $\frac{9400221}{1984}$ | $\frac{9400221}{1984}$ | $\frac{4698501}{992}$ |
| orbits per level of $13440H_5$: $\frac{147105}{31}$ / $\frac{294105}{62}$ / $\frac{588105}{124}$ / $\frac{147000}{31}$ | 1,161 / 0 / 0 / 0 | 1,161 / 0 / 0 / 0 | 962 / 0 / 0 / 0 | 1,161 / 3,444 / 0 / 0 | 1,161 / 3,444 / 0 / 0 | 1,161 / 3,444 / 292 / 33,038 |
| pairs with equal invariant keys searched for equivalence; equivalent | 9,170; 0 | 9,170; 0 | 8,365; 0 | 39,664; 0 | 39,664; 0 | 448,699; 0 |
| stabiliser orders recounted: mismatches with the file | 0 | 0 | 0 | 0 | 0 | 0 |
| labelled partitions $\sum\lvert G_5\rvert/\lvert\mathrm{Stab}\rvert$ | 9,234,964,480 | 9,234,964,480 | 7,952,824,320 | 41,152,921,600 | 41,152,921,600 | 355,532,800,000 |
| family A above $f$: predicted orbits; not in the list; list orbits not predicted | 1,161; 0; 0 | 1,161; 0; 0 | 962; 0; 0 | 4,605; 0; 0 | 4,605; 0; 0 | 37,935; 0; 0 |
| **test (b)**: restrictions above $f$; distinct; not in the list; orbits hit | 10,358; 6,489; **0**; 225 | 10,358; 6,489; **0**; 225 | 9,460; 6,019; **0**; 210 | 10,358; 6,489; **0**; 225 | 10,358; 6,489; **0**; 225 | 10,974; 7,015; **0**; 336 |
| **test (a)**: neighbours evaluated; above $f$; distinct; not in the list; orbits hit | 1,279,652; 19,662; 8,435; **0**; 1,161 | 1,279,652; 19,662; 8,435; **0**; 1,161 | 1,047,254; 16,018; 7,149; **0**; 962 | 5,211,900; 90,234; 36,685; **0**; 4,605 | 5,211,900; 90,234; 36,685; **0**; 4,605 | 42,778,974; 1,093,141; 396,009; **0**; 37,935 |
| **leaves of the run**: distinct partitions; not equivalent to a list line; list lines hit by no leaf | 112,421; **0**; 0 | 112,435; **0**; 0 | 95,541; **0**; 0 | 474,822; **0**; 0 | not run (the bare list equals list 4) | not run |
| cross-check with `d5orbits` | agrees | agrees | agrees | agrees | agrees | agrees |

Lists 1 and 2 are the same set of 1,161 orbits (two runs at different floors; no orbit has $K_5$ between the floors); lists 4 and 5 are the same set of 4,605 orbits.

**Verdict for all six lists: no test refutes (CERT$_f$).** Each list has correct values, no duplicate orbit, correct stabiliser orders, is closed under the two kinds of local moves, contains every restriction above $f$ of the known level-6 partitions, and is exactly the predicted family-A set above its floor. For lists 1 to 4 every complete partition written by the run is equivalent to a list line and every line is hit.

The properties (L1), (L2), (L3) of the structure theorem on these lists: `verification2/structure-theorem-check.md`, Section 4 (0 failures on all six).

Remarks.
- Test (a) only sees neighbours whose own $K_5$ exceeds $f$. A missing orbit that is not within one move or one swap of a listed orbit would not be detected.
- Test (b) reaches 210 to 336 orbits of a list, so it says nothing about the others.
- The same harness was run beforehand on the predicted list itself (family A above 4739.70) with the same outcome: 0 partitions outside in (a) and (b).
- The leaves of the runs were also re-evaluated one by one against the engine's values (reported to the orchestrator earlier: 0 value mismatches, all pair-free, largest $K_5=\frac{2351283}{496}$ in every run, including the threshold run at $\tau=\frac{2351283}{496}$).

## List 7: floor $f_4=\frac{9395193}{1984}=4735.4803$ (added in version 3)

File: `orbits5.txt` of `solvers/lists/d5list_tau9395193_1984_run1_runner11.zip` (zip sha256 `2a924ccd...fc49`, file sha256 `a12fee3c...fe37`). With Corollary S3 this list would give $\tau=\frac{M+62f_4}{63}=\frac{98651183}{20832}$, $\tau/13440=\frac{98651183}{279982080}=0.352348$ (arithmetic confirmed). All figures computed, exact, with the programs of the Method section; new programs `listvals.py`, `listcmp.py`, `famA_cmp2.py`, `nbtest.py` are in the code zip.

| Test | Result |
|---|---|
| lines, all distinct, all pair-free | 49,365 |
| columns $S_5$, $m$, $W$ against my exact $H_5$, $\omega_5$, number of blocks: mismatches | 0 |
| elements with $K_5\le f_4$ | 0 |
| $\max K_5$; $\min K_5$ | $\frac{2351283}{496}=M$; $\frac{18790785}{3968}=4735.5809$ |
| orbits per level of $13440H_5$: $\frac{147105}{31}$ / $\frac{294105}{62}$ / $\frac{588105}{124}$ / $\frac{147000}{31}$ / $\frac{587895}{124}$ | 1,161 / 3,444 / 292 / 33,090 / 11,378 |
| distinct values of $K_5$; numbers of blocks | 112; 5 to 11 (792, 10,630, 18,161, 15,439, 4,129, 208, 6 orbits) |
| pairs with equal invariant keys searched for equivalence; equivalent | 620,486; 0 |
| stabiliser orders recounted: mismatches with the file | 0 (orders 64 to 4,608) |
| labelled partitions $\sum\lvert G_5\rvert/\lvert\mathrm{Stab}\rvert$ | 466,392,371,200 |
| part with $K_5>\frac{18945}4$ against list 6 | 37,935 lines, literally the 37,935 strings of list 6; 0 in one file only |
| family A above $f_4$ (the structure agent's file `famA_list_f9395193_1984.txt` of `structure/predictions-list-mode.zip`, used as data): rows; columns against my evaluator; rows not equivalent to a list line; list lines not hit; lines hit twice; stabiliser orders different | 49,365; 0 mismatches; 0; 0; 0; 0 |
| (L1): number of level-5 planes for which the orbit is 2-blind, of these with a top | (1, 1) for all 49,365; failures 0 |
| (L2): 1,382,220 restrictions to the 28 hyperplanes with normal outside $\langle u,v\rangle$ | exactly one level-4 blindness plane, with a top, no blind line, for all; failures 0 |
| (L3): 148,095 restrictions to the 3 hyperplanes with normal in $\langle u,v\rangle$ | no level-4 blindness plane and exactly one blind line for all; failures 0 |
| **test (b)**: restrictions above $f_4$; distinct; not in the list; orbits hit | 10,974; 7,015; **0**; 336 |
| **test (a)**: neighbours evaluated; above $f_4$; distinct; not in the list; orbits hit | 56,904,640; 1,466,539; 508,122; **0**; 49,365 (12,880,793 candidate pairs searched) |

The family-A comparison is two-sided and orbit by orbit: every predicted representative is carried onto exactly one list line by an explicit group element (re-applied in Python), and every list line is hit exactly once. No orbit with $K_5=f_4$ is listed (the prediction has 48 such orbits; they must be absent, the list being strict).

**Verdict for list 7: no test refutes (CERT$_{f_4}$)**; the list is exactly the predicted family-A set above $f_4$, and (L1), (L2), (L3) hold on all of it.

Note on the programs. For this list test (a) was run by `nbtest.py`, which does the same as `cert_tests.py` in chunks of 20,000 neighbours: the single-pass version needed more memory than the machine had free while other jobs were running, and was stopped. The leaves of the run were not compared with the list.

## Not checked here

- That a list run is complete (the engine in list mode, the bounds it uses, the $d=4$ input list). These rest on the engine reports and on the $d=4$ lists, not on these tests.
- Neighbours at distance two or more.
- The leaves of the runs of lists 5, 6 and 7 against their lists.
