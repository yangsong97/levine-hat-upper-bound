# An independent $d=5$ engine (`hsearch`): confirmations of $17/48$ and of the thresholds below it

Author: literature agent. Code, logs and test scripts: `literature/d5-engine-code-logs.zip`.
Status words: **proven** (proof here or in the cited file, which I checked), **computed** (exact integer arithmetic).

## 1. Results

Each row is one complete run that ended without abort and **found no partition** (computed; the proofs that such
a run implies the bound are in Sections 3 to 5). Units $1/13440$. $\Gamma=224$: the run proves $\max H_5\le\tau/13440$.
$\Gamma=\frac{589}2$: the run proves $\mathcal K(Q)=13440H_5(Q)-\frac{141}{62}\,\omega_5(Q)\le\tau$ for all pair-free $Q$, hence
$V_2\le\max H_{10}\le\tau/13440$ (Corollary 4 of `reductions/d6-feasibility.md`).

| $\tau$ | $\Gamma$ | bound on $V_2$ | version | member list above $F_2$ (members) | roots (closed at the root) | first-level tasks | nodes with 1 / 2 / 3 / more hyperplanes | complete partitions reached | CPU; wall | result |
|---|---|---|---|---|---|---|---|---|---|---|
| 4760 | 224 | $17/48=0.354167$ | 2 | 4760 (23,848,160) | 291 (136); from the member list | 328,012 | 2,798,313 / 4,218,775 / 0 / 0 | 0 | 3 min; 47 s | nothing found |
| 4760 | 224 | $17/48=0.354167$ | 6 | 4760 (23,848,160) | 291 (136); from the member list | 480,657 | 2,882,459 / 3,891,101 / 0 / 0 | 0 | 5 min; 214 s | nothing found |
| 4760 | $589/2$ | $17/48=0.354167$ | 2 | 4760 (23,848,160) | 291 (160); from the member list | 230,930 | 2,229,387 / 1,091,437 / 0 / 0 | 0 | 1 min; 21 s | nothing found |
| 4758 | $589/2$ | $793/2240=0.354018$ | 2 | 4753 (85,473,696) | 629 (485); from the member list | 671,411 | 4,831,658 / 4,655,908 / 0 / 0 | 0 | 2 min; 59 s | nothing found |
| 4756 | $589/2$ | $1189/3360=0.353869$ | 2 | 4753 (85,473,696) | 761 (537); from the member list | 933,077 | 6,176,000 / 10,023,404 / 0 / 0 | 0 | 3 min; 67 s | nothing found |
| 4754 | $589/2$ | $2377/6720=0.353720$ | 2 | 4753 (85,473,696) | 762 (504); from the member list | 1,176,160 | 7,375,958 / 21,581,156 / 0 / 0 | 0 | 9 min; 172 s | nothing found |
| 4754 | $589/2$ | $2377/6720=0.353720$ | 6 | 4753 (85,473,696) | 762 (504); from the member list | 1,003,111 | 6,931,307 / 11,113,519 / 0 / 0 | 0 | 9 min; 281 s | nothing found |
| 4752 | $589/2$ | $99/280=0.353571$ | 2 | 4750 (269,789,856) | 1,972 (1,675); from the member list | 5,181,311 | 35,629,397 / 390,895,199 / 252,324 / 0 | 144 | 60 min; 1369 s | nothing found |
| 4746 | $589/2$ | $113/320=0.353125$ | 6 | 4746 (287,691,936) | 2,021 (1,326); from the floor-4740 orbit file | 6,051,080 | 24,658,666 / 2,259,354,196 / 16,351,537 / 4,484,588 | 1,748; 1,748 distinct, largest $\mathcal K$ among them $4724.253024$ | 782 min; 7 root ranges on helper machines | nothing found |

**Threshold 4742 and the list of everything above $f_1$** (computed; not rows of the table, which holds threshold runs that found nothing). $\tau=4742$ with version 8, revision 1 (kit `literature/hsearch8-kit-v1.zip`): 4,170 of the 4,182 roots are complete with nothing found (roots 0 to 46 and 59 to 4181; all 203,256 complete partitions scored there re-evaluated, largest $\mathcal K$ among them 4740.3478); the roots 47 to 58 were not run at 4742 and are settled by the list run. The **list run at $f_1=18803685/3968=4738.8319$** with version 8, revision 2 (kit `literature/hsearch8-kit-v2.zip`, Section 5.5) is complete over all 5,362 roots. Result: **the pair-free $d=5$ partitions with $\mathcal K>f_1$ are exactly 1,161 orbits, the same orbits as in the solvers engine's list at $f_1$**, and $\max\mathcal K=M=2351283/496=4740.4899$, hence $V_2\le M/13440=783761/2222080=0.352715$. The statement rests on: the proofs of Sections 3 to 5 (list mode: 5.5); Corollary 4 of `reductions/d6-feasibility.md`; and the complete list of pair-free $d=4$ orbits above $f_1$ (the 5,362 roots) and above 4742 (the members), both parts of the $d=4$ list above 4730, whose pair-free part is confirmed by a second, independently written enumeration (`literature/d4-lists.md`, Section 4). This bound was obtained before by the solvers engine (`STATUS.md`) and has since been superseded there; the statement here is its confirmation by a second engine written without reading the first, not a new bound. Details below. The runs from 4746 down reach complete partitions, so their verdicts depend on the leaf rule, tested two-sidedly in Section 6, items 7, 9 and 13. **Second reader** (Verifier 2): `verification2/d5-engine-v4-check.md` (Sections 4.4 to 4.6 and 5.4: verified, no gap) and `verification2/d5-engine-base-check.md` (Sections 2, 3, 4.1 to 4.3, 5.1 to 5.3 and 5.5 of version 5 verified as proofs; `hsearch8.cpp` revision 2 read completely, `hsearch6.cpp` and `hsearch2.cpp` through their differences; no error, no gap that affects a result). Its three remarks on the text are taken up in this version: the cap for placed parts with more than 16 blocks (4.1), one meaning of "Test A discards" throughout, and the rule for frames within a level (5.2, used in the proof of 5.3). The wording of Section 5.5 on the roots under which an orbit is written (must / may / never) is of version 9 and has not been second-read.

**List run at $f_1=18803685/3968=4738.8319$: complete.** Version 8, revision 2, kit `literature/hsearch8-kit-v2.zip`, mode `list`; logs in `literature/runs/hsearch8v2_list_*.zip`.

| roots | member list above (members) | logs | roots (closed at the root; split into parts) | first-level tasks | nodes with 1 / 2 / 3 / more hyperplanes | complete partitions scored (with exact $\omega_5$) | reports | largest upper bound among the scored | CPU |
|---|---|---|---|---|---|---|---|---|---|
| 0 to 58 | 4746 (18,356,408) | 149 | 59 (0; 6) | 7,846,958 | 52,205,380 / 3,417,756,716 / 68,464,489 / 26,494,410 | 40,829,184 (883,480) | 287,724 | $4741.769153$ | 136.3 h |
| 59 to 5361 | 4742 (48,292,568) | 7 | 5,303 (3,378; 0) | 78,015,522 | 591,712,904 / 157,169,853 / 106,940 / 0 | 15,228 (0) | 0 | $4724.407258$ | 7.0 h |

Together: 5,362 roots, 85,862,480 first-level tasks, 40,844,412 complete partitions scored, 287,724 reports, 3,355,314 re-verifications of the penalty bound and 26,363 of the split bound from the definitions (0 failures), 143.3 CPU-hours. `check_shards.py`: every root exactly once (roots split into parts: all 16 residues, tasks adding up), identical parameters, all "must be 0" counters 0, no `UNHANDLED`.
`leafcheck.py` on all leaf files: 945,636 lines, 305,741 distinct complete partitions re-evaluated from the definitions, all engine totals equal; the partitions with exact $\mathcal K>f_1$ among them are exactly the 75,936 distinct partitions of the found files (287,724 lines; wrongly reported 0, missing 0); the largest $\mathcal K\le f_1$ among the re-evaluated partitions is $f_1$ itself (the floor is a value that $\mathcal K$ attains; the list consists of the partitions strictly above it).

**Reduction to orbits** (`listreduce.py`: `d5canon`, exact $H_5$ and $\omega_5$ of every representative): 287,724 reports = 75,936 distinct labelled partitions = **1,161 orbits**, 9,234,964,480 labelled partitions, 15 levels of $\mathcal K$ from $4739.779234$ to $4740.489919$; largest $\mathcal K=2351283/496$, attained by 58 orbits ($13440H_5=147105/31$, $\omega_5=17/8$).
Against the solvers engine's list at $f_1$ (`orbits5.txt`, sha256 `7be170e9…17dc`, 1,161 orbits): the same orbits, the same exact values and stabiliser orders, the same counts and masses on every level (`listcmp.py`).

Reports per root (`foundcheck.py`; the root of a reported partition is read off its first 30 labels; every root not listed has no report):

| root | $13440H_4$ of the root | reports | distinct partitions | orbits | orbits not among those of the roots 0 to 10 | $\mathcal K$ from .. to | orbits having the root as a largest restriction / only as a lower one |
|---|---|---|---|---|---|---|---|
| 0 | 4788 | 19,260 | 3,648 | 424 | 0 | 4739.7792 .. 4740.3478 | 424 / 0 |
| 1 | 4788 | 19,260 | 3,648 | 416 | 0 | 4739.7792 .. 4740.4899 | 416 / 0 |
| 2 | 4788 | 19,260 | 3,648 | 416 | 0 | 4739.7792 .. 4740.4899 | 416 / 0 |
| 3 | 4788 | 19,260 | 3,648 | 218 | 0 | 4739.7792 .. 4740.3478 | 218 / 0 |
| 4 | 4788 | 19,260 | 3,648 | 218 | 0 | 4739.7792 .. 4740.4899 | 218 / 0 |
| 5 | 4788 | 19,260 | 3,648 | 218 | 0 | 4739.7792 .. 4740.4899 | 218 / 0 |
| 6 | 4788 | 19,260 | 3,648 | 222 | 0 | 4739.7792 .. 4740.3478 | 222 / 0 |
| 7 | 4788 | 19,260 | 3,648 | 222 | 0 | 4739.7792 .. 4740.4899 | 222 / 0 |
| 8 | 4788 | 19,260 | 3,648 | 222 | 0 | 4739.7792 .. 4740.4899 | 222 / 0 |
| 9 | 4788 | 55,896 | 20,256 | 286 | 0 | 4739.7792 .. 4740.3478 | 286 / 0 |
| 10 | 4788 | 55,896 | 20,256 | 102 | 0 | 4739.7792 .. 4740.3478 | 102 / 0 |
| 19 | 4781 | 432 | 432 | 102 | 0 | 4739.7792 .. 4740.4544 | 0 / 102 |
| 28 | 4781 | 432 | 432 | 116 | 0 | 4739.9214 .. 4740.4544 | 0 / 116 |
| 36 | 4781 | 80 | 80 | 34 | 0 | 4739.7792 .. 4739.9924 | 0 / 34 |
| 38 | 4781 | 432 | 432 | 66 | 0 | 4739.7792 .. 4740.4544 | 0 / 66 |
| 41 | 4781 | 432 | 432 | 66 | 0 | 4739.9214 .. 4740.4544 | 0 / 66 |
| 42 | 4781 | 432 | 432 | 66 | 0 | 4739.9214 .. 4740.4544 | 0 / 66 |
| 46 | 4781 | 80 | 80 | 34 | 0 | 4739.7792 .. 4739.9924 | 0 / 34 |
| 51 | 4781 | 36 | 36 | 2 | 0 | 4739.7792 .. 4739.7792 | 0 / 2 |
| 53 | 4781 | 36 | 36 | 4 | 0 | 4739.7792 .. 4739.7792 | 0 / 4 |
| 55 | 4781 | 100 | 100 | 18 | 0 | 4739.7792 .. 4739.7792 | 0 / 18 |
| 57 | 4781 | 100 | 100 | 12 | 0 | 4739.7792 .. 4739.7792 | 0 / 12 |

Every orbit of the union is reported under each root that is one of its largest hyperplane restrictions: 2,964 pairs (orbit, root), 2,964 present, 0 missing.

**Consequences for the thresholds above $M$.** The complete list gives $\max\mathcal K=M=2351283/496$, hence nothing above any $\tau\ge M$; in particular the threshold $\tau=4742$, whose own run with kit version 1 covers 4,170 of its 4,182 roots with nothing found, is settled for the remaining roots 47 to 58 by their list logs (a root whose list run at $f_1$ is complete and whose largest reported $\mathcal K$ is at most $M<4742$ has no partition above 4742), and so are 4743 and 4744.

"Member list above $F_2$": the complete list of pair-free $d=4$ partitions with $13440H_4>F_2$; "roots": the
pair-free $d=4$ orbits with value $>\tau$ (all of them are in the member list when $F_2\le\tau$; for the hybrid
runs, $F_2>\tau$, they are read from the orbit file of the floor-4740 list: the two-floor rule, Section 5.3). Nodes are counted by the number
of hyperplanes placed in addition to the root hyperplane. "Leaves" are complete partitions reached and scored
exactly; where the number is 0 the verdict does not depend on the leaf rule at all.

**Scope, stated exactly.**

- The search covers **pair-free** partitions only (no block contains both $(a,0)$ and $(a,1)$). The step to all
  partitions is the pair lemma (`literature/summary.md`; L1 of `solvers/README.md` as cited by
  `reductions/d6-feasibility.md`): splitting a pair never lowers $H_d$.
- Each run relies on the **completeness of the pair-free $d=4$ list above $\min(F_2,\tau)$**
  (`literature/d4-lists.md`, proven + computed; equal to the solvers agent's lists on the pair-free part at
  floors 4760, 4750, 4740). The member list is used in exactly one way: *a hyperplane restriction that is not a
  member has value $\le F_2$.* The roots file is used in one way: *the largest hyperplane restriction of a
  partition with $\mathcal K>\tau$ has value $>\tau$ and is therefore, up to symmetry, one of the roots.*
- Runs with $\Gamma=\frac{589}2$ rely in addition on Corollary 4 of `reductions/d6-feasibility.md` (verified by the
  structure agent; I have read the proof and found no error, but did not write a separate verification).
- sha256 of the sources and lists: tables below, and `ladder_hashes.txt`, `ladder3_hashes.txt`, `ladder4_hashes.txt` in the zip.

**Inputs.** Orbit files (from `literature/d4-lists-orbits.zip`; one line per orbit: value, orbit size, representative; sorted by decreasing value, each file is a prefix of the next):

| file | enumeration that produced it (`literature/d4-lists.md`) | orbits (pair-free) | sha256 |
|---|---|---|---|
| `F4760.orbits` | `d4list` with $L=104$: all partitions with $13440H_4>4760$ | 291 (291) | `086ba779b37cc1e5f733c6f088aca1a550407754f2c6d9a0a9d8342787d8e8b1` |
| `F4750.orbits` | `d4list` with $L=110$: all partitions with $13440H_4>4750$ | 2,114 (1,972) | `92f17bb6639401e69c93b374c107c8d300e60467a1f029ef4056b62b85061fec` |
| `F4740.orbits` | `d4list` with $L=120$: all partitions with $13440H_4>4740$ | 4,451 (4,185) | `8bda0bc53fb2e62f819a5c5a33a8b4f1b32be5aa02adf12017aaeee2b5308204` |

Member lists (all labelled images of the pair-free orbits with value $>F_2$, built by `mklist`/`mklist2`; the result does not depend on which of the orbit files is used):

| file | $F_2$ | pair-free orbits, levels | labelled members | sha256 |
|---|---|---|---|---|
| `list4_4760.bin` | 4760 | 291; levels 4788 down to 4763.5 | 23,848,160 | `c032a40223fcbacf27f4466c05291a26041dcc2c639ceb768ae2979bbed316de` |
| `list4_4753.bin` | 4753 | 762; levels 4788 down to 4754.75 | 85,473,696 | `b40b2e4820477126f12fb1b2ce9577b5c53058de3fa3f906dcd9c729534c145a` |
| `list4_4750.bin` | 4750 | 1,972; levels 4788 down to 4753 | 269,789,856 | `9fa6cac76826c47649d91b63b8f0916e05b3970c9b304bdfb0180aab7bce1ef5` |
| `list4_4746.bin` | 4746 | 2,021; levels 4788 down to 4747.75 | 287,691,936 | `9041f2f23a0c623a03f9aa2feed1b28696554c845695283fd94f280564836772` |

Sources: `hsearch2.cpp` `64ce49b11d79ef33e0e098b614ac2ba0e97cc6a0b2aa89e0a681ebdd0f2251e9`, `ebdaf2200cb985a33f3112db9fbdd17a48c53a53f50140e9274cd91220051dd0`; `hsearch6.cpp` `1724c56d37f9251f0cc5cb20131535e564e2abc31c93868df0add731b10527fc`, `2ebc59e0df08372bd5365ee786f0a05a97e7e3cf22cc2b9760a355faccb21d1d`; `mklist.cpp` `b7666f4a4a263efa6fb14f12ea7bdb3f91a541e8bd28e997061c9b272731fef5`; `mklist2.cpp` `686362d2176e74bf20777d776cdbc08be79351a299956bf686f15b010fcc4f69` (two hashes = two revisions, see Section 7).

What each run relies on (completeness of the pair-free $d=4$ list above the stated values) and how it was decided:

| $\tau$, $\Gamma$, version | member floor $F_2$: levels in the list, enumeration | root floor $\tau$: number of roots, lowest level, enumeration | complete partitions reached; rule that decided | logs |
|---|---|---|---|---|
| 4760, 224, v2 | 4760: $\ge4763.5$ (291 orbits), floor-4760 enumeration | 291, $\ge4763.5$, floor-4760 enumeration | none; the verdict does not depend on the leaf rule | `hsearch2_5_tau4760_g224.log` |
| 4760, 224, v6 | 4760: $\ge4763.5$ (291 orbits), floor-4760 enumeration | 291, $\ge4763.5$, floor-4760 enumeration | none; the verdict does not depend on the leaf rule | `hsearch6_5_tau4760_g224.log` |
| 4760, $589/2$, v2 | 4760: $\ge4763.5$ (291 orbits), floor-4760 enumeration | 291, $\ge4763.5$, floor-4760 enumeration | none; the verdict does not depend on the leaf rule | `hsearch2_5_tau4760_g589.log` |
| 4758, $589/2$, v2 | 4753: $\ge4754.75$ (762 orbits), floor-4750 enumeration | 629, $\ge4760$, floor-4750 enumeration | none; the verdict does not depend on the leaf rule | `hsearch2_5_tau4758_g589.log` |
| 4756, $589/2$, v2 | 4753: $\ge4754.75$ (762 orbits), floor-4750 enumeration | 761, $\ge4756.5$, floor-4750 enumeration | none; the verdict does not depend on the leaf rule | `hsearch2_5_tau4756_g589.log` |
| 4754, $589/2$, v2 | 4753: $\ge4754.75$ (762 orbits), floor-4750 enumeration | 762, $\ge4754.75$, floor-4750 enumeration | none; the verdict does not depend on the leaf rule | `hsearch2_5_tau4754_g589.log` |
| 4754, $589/2$, v6 | 4753: $\ge4754.75$ (762 orbits), floor-4750 enumeration | 762, $\ge4754.75$, floor-4750 enumeration | none; the verdict does not depend on the leaf rule | `hsearch6_5_tau4754_g589.log` |
| 4752, $589/2$, v2 | 4750: $\ge4753$ (1,972 orbits), floor-4750 enumeration | 1,972, $\ge4753$, floor-4750 enumeration | 144; each rejected because already $h_5-\kappa\,\omega_{\rm node}\le\tau$ with the exact $h_5$ and the lower bound of $\omega_5$ (so $\mathcal K\le\tau$ a fortiori) | `hsearch2_5_tau4752_g589.log` |
| 4746, $589/2$, v6 | 4746: $\ge4747.75$ (2,021 orbits), floor-4740 enumeration | 2,021, $\ge4747.75$, floor-4740 enumeration | 1,748; each rejected because already $h_5-\kappa\,\omega_{\rm node}\le\tau$ with the exact $h_5$ and the lower bound of $\omega_5$ (so $\mathcal K\le\tau$ a fortiori); 1,748 distinct, largest $\mathcal K$ among them $4724.253024$ | 7 logs `hsearch6_5_tau4746_g589_hyb4746_r*` |

**Independence, stated exactly.** The programs were written from the mathematics. Shared with the other
engines: the pair lemma, the refined hyperplane average and the additive penalty theorem of the structure agent
(Theorem 1 of `structure/pruning-bounds.md`), whose proofs I re-derived (Section 4.3), the $\Gamma$ corollary, and my
own oscillation lemma. I have not read `solvers/README.md`, `solvers/d5-node-spec.md`, `solvers/RUNBOOK-d5.md` or any
code of the solvers agent, and I used no code of the structure or reductions agents. I have read
`reductions/split-bound.md` (which quotes some conventions and measurements of the solvers' engine); the split bound
(own implementation of its Theorem S' and Proposition 3, Section 4.4) is used in the runs of version 8 only. I read two
data files of the solvers agent (orbit lists `orbits5.txt`, no code) for the comparisons of Section 6, item 12: the
list at $47397/10$ after my own list under root 0 existed, the list at $18803685/3968$ after my own list under the roots
0 to 10 existed (the runs of the remaining roots were already running with fixed inputs and take nothing from it). As auditor I had read the repository's `bb5Z.cpp`; the design here shares
nothing with it (no label-by-label placement, no frame tables, no envelope, no lex-leader rule). No parameter was
tuned towards another engine's counts.

## 2. Objects

Directions $a\in\{1,\dots,31\}=\mathbb F_2^5\setminus0$, labels $(a,b)$, index $2(a-1)+b$; $(a,b)$ covers $x$ iff
$a\cdot x+b=1$. Hyperplanes $T_t=\{a:a\cdot t=0\}$, $t=1,\dots,31$; $T_{16}=\{a<16\}$ is the *root hyperplane*.
$G_5$: the maps $(a,b)\mapsto(Ma,\ b+c\cdot a+s)$, $M\in GL(5,2)$; they preserve $H_5$ and $\omega_5$.
$h_5=13440H_5$, $h_t=13440\,H_4(P|_{T_t})$. The *member list* $\mathcal L$: all labelled pair-free partitions of the
30 labels of the $d=4$ game with value $>F_2$, as sorted restricted-growth keys; it is closed under $G_4$, so
membership of $P|_{T_t}$ does not depend on the linear coordinates chosen on $T_t$.

**Node** of the search: a set of hyperplanes whose labels are placed (the unplaced directions then form a coset
of 16, 8, 4, 2 or 1 directions, or nothing), a partition $B$ of the placed labels into $K$ blocks, a set of
hyperplanes *declared low* (not a member, so $h_t\le F_2$) and, in version 6, limits $\mathrm{lim}_t\le h_R$ on the
values of the hyperplanes ($h_R$ = value of the root). A pair-free partition $P$ *belongs* to the node if $P$
restricted to the placed labels is $B$, the declared hyperplanes are not members, and $h_t(P)\le\mathrm{lim}_t$ for all
$t\ne16$ (version 2: $\mathrm{lim}_t=h_R$).

## 3. Reduction to roots

Let $P$ be pair-free with $\mathcal K(P)>\tau$; then $h_5(P)>\tau$ and, by the hyperplane average, its largest
hyperplane value is $>\tau$. $G_5$ is transitive on hyperplanes and the stabiliser of $T_{16}$ induces all of $G_4$
on its labels, so after a symmetry $P|_{T_{16}}$ is the representative $R$ of a pair-free orbit with value $>\tau$,
and $h_t(P)\le h_R$ for all $t$.

## 4. The tests and why they are valid

### 4.1 Caps and the refined average

For a node and a hyperplane $t$ choose coordinates on $T_t$ in which the placed labels come first; the members
that extend the placed part of $T_t$ are then one contiguous range of the sorted list. $\mathrm{cap}_t$ is: the value
of the member if $T_t$ is complete and is a member; $\min(F_2,\mathrm{lim}_t)$ if $T_t$ is complete and not a member, or
declared low, or no member extends its placed part (this includes a placed part with more than 16 blocks: no
member has more than 16 blocks, which the list builders check for every member, stopping otherwise); otherwise
$\min(\mathrm{lim}_t,\ \text{largest value in the range})$; for the root hyperplane, $h_R$. A node in which a complete
hyperplane is a member with value $>\mathrm{lim}_t$, or is a member although declared low, contains no partition and
is dropped. For every $P$ in the node $h_t(P)\le\mathrm{cap}_t$ (completeness of $\mathcal L$).

Refined average (`structure/notes-limits-and-solvers.md` B3; verified in `literature/verification-structure.md`):
$31\,h_5(P)\le\sum_th_t(P)-224\,\omega_5(P)$, $\omega_5(P)=\mathbb E_U\min_t\mathrm{osc}_{T_t}(U)$.

Oscillation at a node (my lemma, `literature/d4-lists.md` 2.3 and 2.4; Proposition 5 and Lemmas 3, 4 of
`structure/pruning-bounds.md`): with $D(z)$ = the placed directions having exactly one label kept under the keep
pattern $z$ of the $K$ blocks, and $\varphi(s)=\max(\min(s,2),\lceil\sqrt s\,\rceil)$ (non-decreasing, below the
oscillation of every set of $s$ half-kept directions),
$$\omega_{\rm node}=2^{-K}\sum_z\min_t\varphi(|D(z)\cap T_t|)\ \le\ \omega_5(P)\quad\text{for every }P\text{ in the node}.$$
The maximum of this value and the values of the ancestors is used.

**Test A.** Discard the node if $\sum_t\mathrm{cap}_t-\Gamma\,\omega_{\rm node}\le31\tau$. (Below, "Test A discards" always means that
this inequality holds for the caps stated.)

### 4.2 General coefficient $\Gamma$

By Corollary 4 of `reductions/d6-feasibility.md`, for $224\le\Gamma\le\Gamma_D$ and $\kappa=(\Gamma-224)/31$: if
$\mathcal K(Q)=h_5(Q)-\kappa\,\omega_5(Q)\le\tau$ for all pair-free $Q$ then $V_2\le\max H_D\le\tau/13440$
($\Gamma=\frac{589}2$ is valid for $D\ge10$). In the engine $\Gamma$ is an exact rational parameter (`-gamma p q`):
Test A uses $\Gamma$ (valid: $31\mathcal K\le\sum_th_t-\Gamma\omega_5$); Test B below subtracts $\kappa\,\omega_{\rm node}$;
a complete partition is reported iff $\mathcal K>\tau$ with the **exact** $h_5$ and the **exact** $\omega_5$ (all $2^K$
keep patterns, all 31 hyperplanes; the exact $\omega_5$ is computed only when the partition passes with the lower
bound $\omega_{\rm node}$ in its place, which is a necessary condition). For $\Gamma=224$ this is the plain test $h_5>\tau$.

### 4.3 Additive penalty bound (Theorem 1 of `structure/pruning-bounds.md`, re-derived in counting form)

Node with free directions $a_1,\dots,a_f$ ($f\le8$). For a keep pattern $z$: $c_z(x)$ = number of kept placed labels
covering $x$, $M_z=\max_xc_z(x)$, $\mathrm{gap}_z(x)=M_z-c_z(x)$. A direction is *active* in a completion if exactly one
of its labels is kept; that label covers one half of the points. A *penalty system* is a family
$p_a(z,s)\in[0,1]$ ($s$ = which label is kept alone) with
$$\sum_{a}p_a\big(z,s_a(x)\big)\le\mathrm{gap}_z(x)\quad\text{for all }z,x,\qquad s_a(x)=\text{the label of }a\text{ that covers }x.\tag{F}$$

*Lemma.* For a set $A$ of active directions with kept labels $s_a$:
$\max_x\big[c_z(x)+\#\{a\in A:\ s_a\text{ covers }x\}\big]\le M_z+\sum_{a\in A}(1-p_a(z,s_a))$.
*Proof.* Fix $x$; let $A^-$ be the active directions whose kept label does not cover $x$. The left side at $x$ is
$M_z-\mathrm{gap}_z(x)+|A|-|A^-|$. And $\sum_Ap_a(z,s_a)=\sum_{A\setminus A^-}p_a(z,s_a(x))+\sum_{A^-}p_a(z,s_a)
\le\mathrm{gap}_z(x)+|A^-|$ by (F), $p\ge0$ and $p\le1$. $\square$

*Theorem.* For every pair-free completion,
$$62\,H_5=\mathbb E\max_xc_U(x)\ \le\ 2^{-K}\sum_zM_z+\tfrac34f-\sum_a\min_oL_a(o),$$
where $o$ runs over the placements of the two labels of $a$ (two different existing blocks; one existing and one
new block; two new blocks) and $L_a(o)=\mathbb E\big[\mathbf 1(a\text{ active})\,p_a(z,s_a)\big]$ under $o$.
*Proof.* A direction with both labels kept adds 1 at every point (probability $\frac14$, the two labels are in
different blocks); an active one is handled by the lemma (probability $\frac12$ in total). Taking expectations,
the term of $a$ depends only on $z$ and on the bits of the at most two blocks holding its labels; a new block
has a fair bit independent of $z$, whether or not it is shared with other free labels. $\square$

With $p=w/W$ in integers, $A_a(S)=\sum_{z\supseteq S}w_a(z,1)$, $B_a(S)$ likewise for the label $(a,0)$:
$4W2^KL_a$ equals $4[A(i)-A(ij)+B(j)-B(ij)]$, $2[A(i)+B(\varnothing)-B(i)]$, $2[B(j)+A(\varnothing)-A(j)]$,
$A(\varnothing)+B(\varnothing)$ for the four kinds of placement.

**Test B.** With $N_b=4W\sum_zM_z+3fW2^K-\sum_a\min_o4W2^KL_a(o)$: discard the node if
$\frac{13440\,N_b}{62\cdot4W2^K}-\kappa\,\omega_{\rm node}\le\tau$.

The penalties are produced by up to 16 rounds of fictitious play as described in `pruning-bounds.md` Section 2
(per pattern a greedy packing of unit penalties in order of demand; the weights of the rounds are added). (F) holds
by construction for every round and for the sum. Validity does not depend on how the penalties are found; with
`-checkpen n` every $n$-th call re-checks (F) point by point and recomputes $N_b$ by direct summation.
With one free direction the bound is exact (it equals the best completion); the program compares it with the
enumeration whenever that enumeration is done.

### 4.4 Weighted split bound (version 7, option `-split`)

Source of the theorem: `reductions/split-bound.md`, Theorem S', Corollaries 1 and 2, Proposition 3 (reductions
agent; I checked the proofs and found no error; a written second verification belongs to the structure agent).
The implementation here is my own, from the statement, in exact integers. Restated in the notation of this file.

*Setting.* A node with placed directions $\Pi$ and free directions $F$ (a coset, 8, 4 or 2 directions). For a keep
pattern $z$ of the $K$ blocks and a placed direction $a$: $f_z(a)=z(\text{block of }(a,1))-z(\text{block of }(a,0))
\in\{-1,0,1\}$, $\chi_a(x)=(-1)^{a\cdot x}$. A hyperplane $T_w$ is *complete* ($T_w\cap F=\varnothing$), *full*
($T_w\supseteq F$) or *generic*; generic hyperplanes with equal or complementary $T_w\cap F$ form a *class*. The
program builds the classes from these definitions and **checks directly** that every free direction lies in the
same number of hyperplanes of each class (it stops otherwise). A *design* $S$ is a non-empty union of classes
and full hyperplanes; every free direction lies in exactly $c=c_S$ hyperplanes of $S$ (at most 8 classes and
full hyperplanes, so at most 255 designs; with 16 or 1 free directions the bound is not used).
$n_S(a)=\#\{w\in S:a\in T_w\}$, and
$W_z(x)=\sum_{a\in\Pi}\big(c-n_S(a)\big)\,f_z(a)\,\chi_a(x),\qquad D_t(W)=\max_x\big(W(x)-W(x+t)\big),\qquad
A_S=\sum_{z\in\{0,1\}^K}\ \max_{t\ne0}\Big[D_t(W_z)-2\cdot\mathbf 1[t\in S]\;\ell_t(z)\Big],$
with $\ell_t(z)=\varphi(|D(z)\cap T_t|)$, the lower bound of the oscillation of $T_t$ under the pattern $z$ that is
also used for $\omega_{\rm node}$ (4.1, 4.5).

*Theorem (S' with a design; Proposition 3 gives the covering condition).* For every pair-free completion $P$ of
the node, with $g_w$ the function of the hyperplane $T_w$ and $\hat f$ that of $P$,
$c\;\mathbb E\max_x\hat f_U(x)\ \le\ \sum_{w\in S}\mathbb E\max_xg^U_w(x)+\frac{A_S}{2^{K+1}} .$
In the units of this file: $13440H_5=3360+\frac{13440}{124}\mathbb E\max\hat f$ and
$\mathbb E\max g_w=\frac{h_w-3360}{224}=\frac{2N_w}{2^{30}}-15$ (for $d=4$: 60, 480, $2N_w/2^{14}-7$). Hence, with caps
$h_w(P)\le\mathrm{cap}_w$ for $w\in S$ and $\omega_5(P)\ge\omega_{\rm node}$:
$\mathcal K(P)\ \le\ 3360+\frac{13440}{124\,c}\Big(\sum_{w\in S}\frac{\mathrm{cap}_w-3360}{224}+\frac{A_S}{2^{K+1}}\Big)-\kappa\,\omega_{\rm node}.\tag{SB}$

**Test C.** Discard if the right side of (SB) is $\le\tau$ for some design. The comparison is exact (integers,
256-bit products). $A_S$ does not depend on the caps. It is computed once per node (Gray code over the patterns
with the last block not kept, doubled: $W_{\bar z}=-W_z$, $D_t(-W)=D_t(W)$, $D(\bar z)=D(z)$), first for the few
designs that cut recent nodes and, if the node survives, for all designs. The complete table is then used three
times, each time with caps that are valid for the partitions concerned:

1. *the node itself*, with the caps of 4.1;
2. *after "declared low" steps* of 5.1: the caps of the hyperplanes already declared low are replaced by $F_2$
   (the partitions that remain have these hyperplanes not in the list);
3. *member pre-test*: for a member $Q$ on $T_{t_i}$, the cap of $t_i$ is replaced by the value of $Q$; every partition
   below a child obtained from $Q$ is a completion of the present node with $h_{t_i}=$ value of $Q$ and the other caps
   unchanged (caps do not increase from a node to its children), and $\omega_{\rm node}$ of the present node is a
   lower bound for it. If (SB) with these caps is $\le\tau$, $Q$ is skipped. The result depends only on the level
   of $Q$, so it is evaluated once per level and hyperplane.

Which design is tried first has no influence on validity (any design is valid). With `-checksplit n`, at every
$n$-th call $A_S$ of two designs (the one that cut, or a rotating one, and the last one tried) is recomputed
straight from the definition (all $2^K$ patterns, no Gray code, no symmetry) and the covering number is
re-counted; the run reports the number of mismatches, which must be 0.

*Why a partition can be reported fewer times.* The engine may reach the same labelled partition in several
nodes (the enumeration with one free direction does not test the limits of 5.2), and some of these nodes are
discarded by Test C while the partition is reported from another node. The number of reported lines is therefore
not an invariant between versions; the set of kernel classes is (Section 6).

### 4.5 The oscillation table (option `-phi2`)

$\mathrm{mosc}(s)$ = the smallest oscillation $\frac12(\max g-\min g)$ of $g=\sum_{a\in D}\epsilon_a\chi_a$ over all sets $D$ of
$s$ directions of a hyperplane and all signs. Computed exhaustively by `mosc_table.py` (all $3^{15}$ sign patterns;
for $d=4$ all $3^7$): $0,1,2,2,2,3,4,4,4,4,4,4,4,5,5,4$ for $s=0,\dots,15$ (for $d=4$: $0,1,2,2,2,3,4,4$). The largest
non-decreasing minorant is $\varphi_2=0,1,2,2,2,3,4,4,\dots,4$; it agrees with the table of
`structure/pruning-bounds.md` (an independent computation). The earlier versions used
$\varphi(s)=\max(\min(s,2),\lceil\sqrt s\rceil)$, which is 3 for $s=6,\dots,9$. With `-phi2` the program uses $\varphi_2$ in
$\omega_{\rm node}$ and in $\ell_t(z)$. Validity is as in 4.1: the half-kept directions of $T_t$ in a completion contain
$D(z)\cap T_t$, the oscillation is at least $\mathrm{mosc}$ of their number, and $\varphi_2$ is non-decreasing.
### 4.6 Child pre-test with the penalty system of the parent (version 7, option `-penchild`)

Let a node have free directions $a_1,\dots,a_f$ ($f\le8$), $K$ blocks, and a penalty system $p$ satisfying (F) (4.3;
the one left by the last round of fictitious play when Test B did not discard the node). In the proof of the
theorem of 4.3 the term of a free direction $a$ is $L_a(o)=\mathbb E[\mathbf 1(a\text{ active})\,p_a(z,s_a)]$ for the actual
placement $o$ of its two labels in the completion, *relative to the blocks of this node*: label $(a,1)$ in the node
block $i$ or in a block that is not a block of the node, likewise $(a,0)$; a block that is not a block of the node
has a fair bit independent of $z$, whether or not it is shared with other labels. The theorem then takes the
minimum over $o$. If a child of the node places the labels of some of the free directions (those in the
hyperplane of the child), the placement $o_a$ of each of them is known, so for every completion of the **child**
$62\,H_5\ \le\ 2^{-K}\sum_zM_z+\tfrac34f-\sum_{a\text{ placed by the child}}L_a(o_a)-\sum_{a\text{ still free}}\min_oL_a(o),$
with $M_z$, $K$, $f$ and $p$ of the parent. (Same proof: the lemma of 4.3 is applied to the parent's patterns; only the
last step, "take the minimum over $o$", is omitted for the directions whose placement is known.)

**Test D.** The parent keeps the table $4W2^KL_a(i,j)$ for all placements ($i,j\in\{\text{blocks of the node}\}\cup
\{\text{new}\}$), computed from the same sums $A_a(S),B_a(S)$ as in 4.3. It keeps it for up to five penalty systems (the
cumulative weights after rounds 1, 2, 4, 8 and 16 of fictitious play; each satisfies (F) by construction), and the
test is made with each of them. A child is discarded *before* its caps,
$\omega$ and its own penalty bound are computed if the right side above, in the form of Test B with the
$\omega_{\rm node}$ of the parent, is $\le\tau$. With `-checkpen n` the table of one direction is compared, entry by
entry, with the direct summation over all patterns at every $n$-th call (counted with the failures of Test B,
which must be 0).
## 5. Branching, symmetry, completeness

### 5.1 Inner nodes (all versions)

The incomplete hyperplanes that are not declared low and have member extensions with cap above $F_2$ are ordered
(fewest extensions first) as $t_1,\dots,t_r$. Children: for $i=1,\dots,r$, with $t_1,\dots,t_{i-1}$ declared low, every
member $Q$ (value $\le\mathrm{lim}_{t_i}$) extending the placed part of $T_{t_i}$, and every injective partial map of the
blocks of $Q$ that contain no placed label to the existing blocks that have no label in $T_{t_i}$ (unmatched
blocks are new). A partition $P$ of the node lies in exactly the child given by the first $i$ with
$P|_{T_{t_i}}\in\mathcal L$. After $t_1,\dots,t_r$ are all declared low, Test A is applied once more; if it does not
discard the node: with 1 free direction the two labels are placed in all pair-free ways and scored exactly; with 2 or 4 free directions
the labels of half of them (a sub-coset) are placed in all pair-free ways and the children are processed as
nodes; with 8 or 16 the program **aborts** (it never skips). A complete partition is scored exactly.

*Member pre-test (version 6).* Caps do not increase from a node to its children, and in a child obtained by placing
$Q$ on $T_{t_i}$ the cap of $t_i$ is the value of $Q$. So if the sum of caps of the parent (with $t_1,\dots,t_{i-1}$ at
$F_2$), with the value of $Q$ in place of $\mathrm{cap}_{t_i}$, already satisfies the inequality of Test A with the parent's
$\omega$, all children of $Q$ would be discarded; $Q$ is skipped.

### 5.2 First level

The kernel $\{(a,b)\mapsto(a+u\,[a\ge16],\ b+c\,[a\ge16])\}$ ($u<16$, 32 elements) fixes the labels of the root. An
element with $u\cdot t=1$ exchanges the two hyperplanes $t,t+16$ through a frame of the root; the elements with
$u\cdot t=0$ fix $T_t$ and permute the members extending the frame. Kernel elements map the pair of hyperplanes of
every frame to itself and preserve all hyperplane values.

*Version 2 (runs 4760 to 4752).* Frames in a fixed order; for frame $k$: the members on one of its two hyperplanes
that are smallest among their 16 kernel images, with both hyperplanes of the frames before $k$ declared low.
Completeness: for $P$ let $k$ be the first frame with a member hyperplane; a kernel element moves that hyperplane
to the chosen one and its member to the smallest image, and "frames before $k$ have no member" is preserved. The
program stops going through the frames when Test A discards the root with the processed frames declared low, and aborts if
the root is not closed when all frames are low.

*Version 6.* Let $v$ be the largest value of a hyperplane other than the root hyperplane, if one of them is a
member; $v$ is a level of the list with $v\le h_R$. Let $k$ be the first frame containing a hyperplane of value $v$.
After a kernel element, $P$ lies below the task ($v$, $k$, smallest kernel image of the member), in which
$\mathrm{lim}_t=v$ for all $t\ne16$ and $\mathrm{lim}_t$ = the next lower level (or $F_2$) for the hyperplanes of the frames
before $k$. (These limits are upper bounds: every $t\ne16$ has $h_t\le v$ by the definition of $v$; a hyperplane of
a frame before $k$ has value $<v$ by the choice of $k$, and it is either a member, whose value is then a list level
below $v$, or not a member, whose value is then $\le F_2$.) Levels are processed from $h_R$ downwards; when Test A discards the root with all caps clamped at $v$
it discards it for the lower levels too, and the loop ends. If this never happens, the case "no other hyperplane is a
member" is tested with all caps at $\min(F_2,h_R)$; the program aborts if that does not close the root.

*Frames within a level.* Within a level $v$ the frames are taken in the fixed order, and before the tasks of frame
$k$ are created the program applies Test A to the root with exactly the limits of those tasks (all $t\ne16$ clamped at
$v$, the hyperplanes of the frames before $k$ clamped at the next lower level). If it discards, no task is created
for frame $k$ at this level (nor for the later frames, whose limits are smaller still). This is valid: the limits are
upper bounds for every $P$ of such a task, so $31\mathcal K(P)\le\sum_t\mathrm{cap}_t-\Gamma\omega_{\rm node}\le31\tau$ for all of them.

No symmetry is used below the first level.

### 5.3 The two-floor rule (version 6, option `-hybrid`)

A run takes two inputs from the $d=4$ enumeration, and each is used for exactly one statement:

- **Root floor $\tau$.** The roots file contains a representative of every pair-free $d=4$ orbit with value $>\tau$.
  Used only in Section 3 (the largest hyperplane restriction of a partition with $\mathcal K>\tau$ is, up to
  symmetry, a root).
- **Member floor $F_2$.** The member list contains every labelled pair-free $d=4$ partition with value $>F_2$. Used
  only through: *a hyperplane restriction that is not a member has value $\le F_2$* (the caps of Section 4.1).

In the runs of version 2 the two floors were tied ($F_2\le\tau$, roots = the orbits of the member list above $\tau$).
Nothing in Sections 4, 5.1, 5.2 uses $F_2\le\tau$. A *hybrid* run has $F_2>\tau$ and reads the roots from a separate
orbit file.

**Proposition (two-floor rule).** Let $F_2$ and $\tau$ be arbitrary. Assume the roots file is complete above $\tau$ and
the member list is complete above $F_2$. If the run ends without abort and reports no partition, then no pair-free
$Q$ has $\mathcal K(Q)>\tau$.

*Proof.* Let $Q$ be pair-free with $\mathcal K(Q)>\tau$. By Section 3 we may assume that $Q|_{T_{16}}=R$ is a root and
$h_t(Q)\le h_R$ for all $t$. The cap of the root hyperplane is $h_R$, read from the roots file; the root hyperplane
is never looked up in the member list (if $h_R>F_2$ the program checks that $R$ is a member with the same value,
a consistency check of the two inputs, and stops otherwise).

*Case 1: some hyperplane $t\ne16$ is a member.* Then $h_R\ge h_t>F_2$; $v=\max_{t\ne16}h_t(Q)$ is a level of the member
list with $F_2<v\le h_R$, and by 5.2, after a kernel element, $Q$ belongs to one of the tasks of level $v$, or the
level loop has ended at a level $v'\ge v$ because Test A discards the root with all caps clamped at $v'$, or the task
was not created because Test A discards the root with the limits of that task (5.2, frames within a level); both
contradict $\mathcal K(Q)>\tau$, since the clamped caps are upper bounds for $Q$. Below a task, every test is an
upper bound for $\mathcal K$ over the partitions of the node (Section 4, which uses the member list only through
the caps), and the branching is exhaustive (5.1); so $Q$ reaches a complete node and is reported. Contradiction.

*Case 2: no hyperplane other than $T_{16}$ is a member.* Then $h_t(Q)\le\min(F_2,h_R)$ for $t\ne16$, hence
$31\,\mathcal K(Q)\le h_R+30\min(F_2,h_R)-\Gamma\,\omega_{\rm node}(R)$. The program evaluates a quantity that is at least
the right side ($h_R$, plus $F_2$ for each hyperplane whose placed part has member extensions, plus
$\min(F_2,h_R)$ for the others) and aborts unless it is $\le31\tau$. Contradiction. A root with $h_R\le F_2$ is always in
Case 2: it has no tasks and is closed by this test or the run aborts. $\square$

The price of $F_2>\tau$ is weaker caps: a non-member counts $\min(F_2,\mathrm{lim}_t)$, which exceeds $\tau$. The gain is
memory: the list above 4746 has 288 million members (4.9 GB), the list above 4740 would have 761 million.

**What the program cannot check.** Completeness of the two inputs. All runs listed in Section 1 take the roots
and the members from the orbit files of `literature/d4-lists.md` (complete above 4760, 4750 and 4740
respectively; the three files are prefixes of one another), and every run has $\tau\ge4742>4740$. The table
"What each run relies on" in Section 1 lists, for each run, the two floors and the enumeration behind each.
### 5.4 Reduced member lists (version 8)

A key of the member list is the string of the 30 labels of a $d=4$ partition in coordinates $q=1,\dots,15$ of the
hyperplane (label index $2(q-1)+b$, blocks numbered by first occurrence). Let $S$ be the group of the 16 maps
$\sigma_{c,s}:(q,b)\mapsto(q,\ b+c\cdot(q\bmod 8)+s)$, $c\in\mathbb F_2^3$, $s\in\mathbb F_2$. They belong to $G_4$, so the
full list $\mathcal L$ is closed under $S$ and values are preserved; and they only exchange the two labels of
some directions, so they map a key prefix consisting of whole directions to a key prefix of the same length. The
*frame part* of a key or prefix is its first 14 labels ($q=1,\dots,7$); $S$ acts on frame parts.

The reduced list is $\mathcal L_{\rm red}=\{Q\in\mathcal L:\ \text{the frame part of }Q\text{ is the smallest string among its
16 images}\}$ (`mklist3`; 15.7 times fewer members). To look up a prefix $u$ (all prefixes of the engine have at
least 14 labels), the program applies the $\sigma\in S$ for which the frame part of $\sigma(u)$ is smallest.

*Claim.* $Q\mapsto\sigma(Q)$ is a bijection from $\{Q\in\mathcal L:Q\text{ extends }u\}$ onto
$\{Q'\in\mathcal L_{\rm red}:Q'\text{ extends }\sigma(u)\}$, and it preserves values.
*Proof.* $\sigma(Q)\in\mathcal L$ extends $\sigma(u)$, and its frame part is that of $\sigma(u)$, the smallest of its orbit;
so $\sigma(Q)\in\mathcal L_{\rm red}$. Conversely $\sigma^{-1}(Q')\in\mathcal L$ extends $u$. $\square$

So the caps (largest value in the range), the membership tests and the enumeration of the members extending a
prefix are those of the full list; a member found in the reduced list is transformed back by $\sigma^{-1}$ before
it is placed. In addition, version 8 numbers the new blocks of a child by first occurrence in label order, so
that a child does not depend on the order in which the list presents its member. With this, the full list and
the reduced list give identical per-root lines, counters and sets of complete partitions (Section 6, item 11),
which is how the reduced lists are validated. Memory: the list above 4746 has 18.4 million members (312 MB)
instead of 287.7 million (4.9 GB).
**Conclusion.** If a run ends without abort and reports no partition, then no pair-free $Q$ has $\mathcal K(Q)>\tau$.

### 5.5 List mode, parts of a root, member floors per root (version 8)

**List mode.** With `-found` the program writes every complete partition it reaches whose exact value
$\mathcal K=13440H_5-\frac{141}{62}\omega_5$ (exact $\omega_5$, integer arithmetic) is strictly above $\tau$. Nothing else
changes; a threshold run is a list run whose list must be empty.

**Proposition (list mode).** Assume the inputs are complete as in 5.3 and the run ends without abort; let
$\mathcal F$ be the set of partitions written. Then every pair-free $Q$ with $\mathcal K(Q)>\tau$ is equivalent under
$G_5$ to an element of $\mathcal F$. If moreover every element of $\mathcal F$ has $\mathcal K>\tau$, the $G_5$-orbits
meeting $\mathcal F$ are exactly the orbits of pair-free partitions with $\mathcal K>\tau$.

*Proof.* The proofs of Section 3, 5.1, 5.2 and of the proposition of 5.3 take an arbitrary pair-free $Q$ with
$\mathcal K(Q)>\tau$, replace it by an image under $G_5$ (root normalisation in Section 3, a kernel element in 5.2)
and show that this image reaches a complete node and is reported; the hypothesis "nothing is reported" is used
only for the final contradiction. Every test that discards a node, a member or a child is an upper bound for
$\mathcal K$ over the partitions concerned and discards only when that bound is $\le\tau$ (Section 4), so it never
discards the image of $Q$; at the complete node the image is written because its exact value is $>\tau$. The
second statement is the first one together with invariance of $\mathcal K$ under $G_5$. $\square$

That every element of $\mathcal F$ has $\mathcal K>\tau$ is not taken from the engine: every written partition is
re-evaluated from the definitions by `leafcheck.py`, and every orbit representative by `omega5.py`
(`listreduce.py`). The written partitions are many labelled images per orbit (one per kernel image and per
first-level task that reaches it); they are reduced to orbits by `d5canon` (Section 6, item 10).

*Under which roots an orbit is written.* By the proof, an orbit with $\mathcal K>\tau$ is written under every root that
is, up to $G_4$, one of its hyperplane restrictions of largest value. It may be written again under a root that is
one of its restrictions of smaller value. The rule "no hyperplane exceeds the root" is enforced through the limits
$\mathrm{lim}_t$ wherever caps are evaluated (4.1: a node with a complete member hyperplane above its limit is dropped),
but the complete partitions created by the enumeration at a terminal node with one free direction are scored exactly
without evaluating caps. So an image whose hyperplanes above the limit all contain that last direction is written
if no bound discards one of its ancestors. It is never written under a root that is not one of its restrictions
(the root is the restriction to $T_{16}$). The acceptance test per root (`foundcheck.py`) is therefore: the orbits
required by the first sentence are among the orbits written, and every orbit written has the root among its
restrictions; the completeness statement of a list run is about the union over all roots.

**Parts of a root** (`-shard M r`, `parts.sh` of the kit). The first-level tasks of a root are independent: each
starts from the root with its own clamps (5.2), and nothing computed in one task is used in another (the list of
recently successful designs of 4.4 changes only the order in which designs are tried; a node is discarded iff
some design discards it). So the $M$ runs with the tasks number $\equiv r\pmod M$, $r=0,\dots,M-1$, together do the
work of the unsplit root. `check_shards.py` requires all $M$ residues exactly once and that the tasks run add up
to the tasks of the root. Checked on root 59: 1, 2 and 3 parts give identical node and leaf totals.

**Member floors per root.** The proposition of 5.3 is proved for one root at a time ($R$ is fixed in the first
line of the proof and no other root occurs), so the roots may be distributed over runs with different member
lists, each complete above its own floor $F_2$. This is used in the list run at $f_1=18803685/3968$: with
$F_2=4746$, Case 2 fails for some roots (95, 96, 100, 102, 104, 106 of value 4774 and four roots of value 4746;
the program stops with `UNHANDLED`, as it must), so the roots 0 to 58 use $F_2=4746$ and the roots from 59 on
use $F_2=4742$. Case 2 holds whenever $h_R+30F_2-\frac{589}2\omega_{\rm node}(R)\le31\tau$, which for $F_2=4742$,
$\tau=f_1$ needs $\omega_{\rm node}(R)\ge0.45$ for $h_R\le4774$; the roots 59 to 2020 have $\omega_{\rm node}\ge0.75$. This is
not an assumption of the proof: the program evaluates the Case 2 test for every root and stops if it fails.

## 6. Validation

All counts are from the logs in the zip.

1. **Ground truth at $d=4$** (same sources, `-DDIM=4`; hyperplanes = frames, list = the exhaustive $d=3$ table above
   a floor). `plantcheck.py` (independent Python) computes from the known $d=4$ orbits, for every root, all group
   images having that root as restriction of a largest frame, reduced by the kernel; the engine's output,
   reduced by the kernel, must be the same set.
   - Version 2: $\tau=4788$ nothing found; $\tau=4780$: the 59 orbits above 4780; $\tau=4760$: the 291 orbits above
     4760, and the 2,389 kernel classes under 5 roots are **equal** to the expected set. This exercises every
     code path, including the terminal enumerations.
   - Version 6: $\tau=4780$: 361 kernel classes under 2 roots, equal to the expected set; $\tau=4760$: the orbit file of everything found is byte-identical to `F4760.orbits` (291 orbits) and the 2,389 kernel classes under 5 roots are equal to the expected set. Hybrid: $\tau=4783$
     with the member list above 4785 (31 of the roots are at the member floor and not in the member list): the
     kernel classes found are equal to the expected set.
2. **Self-checks inside the runs.** (F) and $N_b$ recomputed from scratch on samples: 0 failures in every run (the
   counts are in the logs: for instance 20,353 nodes at $d=4$, 14,592 in the $\tau=4752$ run). Exactness with one free
   direction: 16,745 nodes at $d=4$, 0 mismatches. (The number of re-verified calls is a per-thread sample, every $n$-th call of
   each thread, so it depends on scheduling and may differ between two runs of the same range; all node, task
   and leaf counts are deterministic.) Test A against the exact value at every scored partition:
   0 violations.
3. **Known solutions at $d=5$.** The 30 inequivalent partitions of value $1401/3968$ of
   `designs/partitions/affine_d5.json`; `plantcheck.py` lists their images whose root restriction is a list
   representative: 218 kernel classes under 10 roots. Replay at $\tau=4745$ (`-replay`: the engine follows only
   children consistent with the target; all 32 kernel images of each target are tried; member floor 4760,
   which is above $\tau$, so this is a test and not a proof): 218 of 218 are reached and reported, with version 2
   and with version 6.
4. **Coefficient $\Gamma$ at $d=4$** (version 2, `-gamma 1245 2`, i.e. $\kappa=9.5$): $\tau=9557/2$: nothing found, which
   re-proves $V_2\le9557/26880$ (Proposition 5 of `reductions/d6-feasibility.md`) by a search instead of by
   evaluating the list; $\tau=4778,4777,4770$: 6, 11, 59 orbits found, equal to the numbers of orbits with
   $13440H_4-9.5\,\omega_4>\tau$ computed by `omega4.py` (independent). The exact-$\omega$ leaf rule was used on 128,
   208 and 4,316 leaves in these runs.
5. **Builders.** `mklist2` (16 bytes per member while building) gives a file byte-identical to `mklist` for the
   floor-4760 list. A third list access, `hsearch3.cpp` (no stored list: the members extending the root's frame
   restrictions are generated per root from the orbit file through an index of canonical frame restrictions),
   gives per-root lines and totals identical to version 2 for $d=4$, $\tau=4780$ (122 roots), $d=5$, $\tau=4760$,
   $\Gamma=224$ (291 roots) and $d=5$, $\tau=4756$, $\Gamma=\frac{589}2$ (761 roots). It is not used for the runs above
   (correct, but slower on heavy roots).

6. **Version 6 against version 2 at $d=5$.** $\tau=4760$, $\Gamma=224$ (members above 4760): version 6 has 480,657
   tasks and 2,882,459 + 3,891,101 nodes, version 2 has 328,012 tasks and 2,798,313 + 4,218,775 nodes; $\tau=4754$,
   $\Gamma=\frac{589}2$ (members above 4753): version 6 has 1,003,111 tasks and 6,931,307 + 11,113,519 nodes, version 2
   has 1,176,160 tasks and 7,375,958 + 21,581,156 nodes. Both versions find nothing in both runs. The counts are
   not expected to agree: the first level is organised differently (5.2: version 6 has one task per member *and
   level of the second-largest hyperplane value*, with all other hyperplanes clamped at that level, and it skips
   members by the bound of the parent). What is compared between the versions is the verdict here and the
   complete sets of partitions found in item 1.
7. **Leaf rule at $d=5$, two-sided** (`gamma5_test.py`, version 6). Targets: the 30 partitions of
   `affine_d5.json` and the representative of family A of `reductions/d6-feasibility.md` ($h_5=147105/31$,
   $\omega_5=\frac{17}8$, $\mathcal K=\frac{2351283}{496}=4740.490$ for $\Gamma=\frac{589}2$), i.e. 219 kernel classes under 10
   roots with 13 distinct values of $\mathcal K$ between 4739.78 and 4740.49, computed by `omega5.py` (independent
   Python, exact rationals). For five thresholds (below all; equal to a middle value of $\mathcal K$; just below,
   equal to, just above the largest $\mathcal K$) the replay must report exactly the targets with $\mathcal K>\tau$,
   once with all bounds on (no bound may cut a target with $\mathcal K>\tau$) and once with all bounds off
   (`-nobounds`: the leaf rule alone decides, including equality $\mathcal K=\tau$, which must not be reported).
   **Passed**, all ten runs:

   | $\tau$ | bounds | targets with $\mathcal K>\tau$ (expected) | reported | wrongly reported | missed | leaves tested with exact $\omega_5$ |
   |---|---|---|---|---|---|---|
   | $4739.000000$ (below all) | on | 219 | 219 | 0 | 0 | 14,016 |
   | $4739.000000$ (below all) | off | 219 | 219 | 0 | 0 | 14,892 |
   | $4740.241179$ (a middle value of K, exactly) | on | 51 | 51 | 0 | 0 | 14,016 |
   | $4740.241179$ (a middle value of K, exactly) | off | 51 | 51 | 0 | 0 | 14,892 |
   | $4740.489918$ (just below the largest K) | on | 1 | 1 | 0 | 0 | 14,016 |
   | $4740.489918$ (just below the largest K) | off | 1 | 1 | 0 | 0 | 14,892 |
   | $4740.489919$ (the largest K, exactly) | on | 0 | 0 | 0 | 0 | 14,016 |
   | $4740.489919$ (the largest K, exactly) | off | 0 | 0 | 0 | 0 | 14,892 |
   | $4740.489920$ (just above the largest K) | on | 0 | 0 | 0 | 0 | 14,016 |
   | $4740.489920$ (just above the largest K) | off | 0 | 0 | 0 | 0 | 14,892 |
8. **Complete partitions reached in the proof runs.** From revision 2 of version 6 (`-leaves`; output only, the
   search is unchanged: identical per-root lines) every complete partition that a run scores is written out.
   `leafcheck.py` (independent Python) recomputes $h_5$ and $\omega_5$ of each: the engine's total must equal the
   exact $h_5$, the engine's lower bound of $\omega_5$ must not exceed the exact value, and the largest $\mathcal K$
   among them is reported in Section 1 where the files exist. Example ($\tau=4748$, root 11): 6 partitions, all
   with $h_5=4724.15$, $\omega_5=\frac{303}{128}$, $\mathcal K=4718.77$.
9. **Versions 7 and 8** (`hsearch7.cpp`: options `-split -phi2 -penchild`, without them it is version 6 with an
   identical per-root line on a test root; `hsearch8.cpp`: the same plus reduced member lists and the canonical
   numbering of new blocks). Gates of version 8 with all options, final source (sha256 `6f19fccda48391f2c2bea744e82625bcbcd4762d4fef8e2c53ec36910ac39835`): $d=4$, $\tau=4760$ (full $d=3$ table): the orbit file of everything found is byte-identical to `F4760.orbits` and the 2,389 kernel classes under 5 roots are equal to the expected set (4,956 re-computations of $A_S$ from the definition, 0 failures; 5,702,469 children discarded by Test D); $d=5$ planted replay at $\tau=4745$ with the reduced list above 4760: 218 of 218 found; $d=5$, $\tau=4754$, $\Gamma=\frac{589}2$, complete run with the reduced list above 4753: nothing found (version 6 had 6,931,307 + 11,113,519 nodes); the two-sided leaf test of item 7 repeated with version 8 and the reduced list: all ten runs agree with the exact values (`gamma5_test_hsearch8.log`).
10. **Canonical forms under $G_5$** (`d5canon.cpp`, independent of the engines; used to reduce lists of found
   partitions to orbits with stabiliser orders). Level-by-level search for the lexicographically smallest image;
   the number of group elements reaching it is the stabiliser order. Tests (`d5canon_test.py`): at $d=4$ the 291
   orbits of `F4760.orbits` give 291 distinct forms, stabiliser order times orbit size is 645,120 in every case,
   and a random image of each has the same form and stabiliser order; at $d=5$ the 30 partitions of
   `affine_d5.json` give 30 distinct forms (stabiliser orders 64, 128, 192), 120 random images agree, and the 218
   planted kernel images reduce to the same 30 forms.
11. **Full list against reduced list (version 8).** Same binary, same options, the member list above the same
   floor once in the full format and once reduced (`mklist3`): $\tau=4746$, roots 0 to 2: every per-root line,
   every counter and the set of complete partitions scored are identical (37,304 / 263,774 / 6,420 / 22 nodes
   under root 0, and so on; 102 complete partitions). $\tau=4754$, complete run (762 roots, 6,931,307 + 58,883 nodes, nothing found): all per-root lines and all counters identical in the two formats.
12. **List mode under one root, against the solvers engine's list** (the only use of another agent's data:
   `orbits5.txt` of `solvers/lists/d5list_tau47397_10_run1_runner11.zip`, read after my own list under root 0
   existed; no code read). Root 0 (the first orbit of value 4788), $f=47397/10$, members above 4746: 1,768,786
   complete partitions scored, 19,080 reports, reduced by `d5canon` to **424 orbits**, all with
   $13440H_5=147105/31$ and $\omega_5$ from $\frac{35}{16}$ to $\frac{39}{16}$ (8, 40, 54, 120, 119, 8, 20, 16, 39 orbits),
   3,707,262,720 labelled partitions. The solvers' 1,161 representatives have 1,161 distinct canonical forms
   under my canonical form, and my stabiliser orders equal theirs in all 1,161 cases. My 424 orbits are all in
   their list; exactly 424 of their orbits have my root 0 as a hyperplane restriction, and this set equals mine;
   $H_5$, $\omega_5$ and the stabiliser order agree for all 424 (`listcmp_root0_f47397.log`). At
   $f_1=18803685/3968$ root 0 gives the same 424 orbits (2,701,690 scored, 19,260 reports); `leafcheck.py`: all
   61,423 leaf lines (13,987 distinct partitions) have the engine's total, and the partitions with exact
   $\mathcal K>f_1$ among them are exactly the 3,648 distinct partitions of the found file; the largest
   $\mathcal K\le f_1$ among them is 4738.7253.
   Root 9 at $f_1$ (16 parts on a helper machine, kit v2): 7,518,158 scored, 55,896 reports, 286 orbits; a per-root form of
   the same comparison (`rootexpect.py`: the orbits of the solvers list at 4739.70 having root $i$ among their largest
   hyperplane restrictions; all 1,161 have their largest restriction among the roots 0 to 10) gives 286 expected, and
   the two sets are equal; `leafcheck.py` on the 173,678 leaf lines: totals equal, found files exactly the scored
   partitions with $\mathcal K>f_1$.
   **Roots 0 to 10 at $f_1$, complete** (41 logs from two helper machines, kit v2; roots 9 and 10 in 16 parts): 1,441,620
   tasks, 39,297,814 complete partitions scored, 285,132 reports = 73,344 distinct labelled partitions = **1,161 orbits**
   (`listreduce_f1_roots0-10.log`), all with $13440H_5=147105/31$, $\omega_5$ from $\frac{17}8$ to $\frac{39}{16}$ in 15 levels,
   largest $\mathcal K=2351283/496$ (58 orbits), 9,234,964,480 labelled partitions. Against the solvers engine's list at
   $f_1$ (`orbits5.txt` of `solvers/lists/d5list_tau18803685_3968_run1_runner3.zip`, sha256 `7be170e9…17dc`, 1,161 orbits):
   the two orbit sets are equal; $H_5$, $\omega_5$ and the stabiliser order agree for all 1,161; orbit counts and masses agree
   on every level (`listcmp_f1_roots0-10.log`). Per root, the orbits found equal the orbits of the solvers list having
   that root among their largest hyperplane restrictions: 424, 416, 416, 218, 218, 218, 222, 222, 222, 286, 102 for the
   roots 0 to 10. Root 0 was run on two machines: the sorted found files are byte-identical. This reproduces the solvers list under the roots 0 to 10. **The list run is complete over all 5,362 roots** (Section 1): no other root carries an orbit outside these 1,161. The other roots do not all come out empty (Section 5.5): the roots 19, 28, 36, 38, 41, 42, 46, 51, 53, 55, 57 (value 4781) give 432, 432, 80, 432, 432, 432, 80, 36, 36, 100, 100 reports = 102, 116, 34, 66, 66, 66, 34, 2, 4, 18, 12 orbits, all among the 1,161, each with the root as a restriction of smaller value than its largest one, 4788; every root not named here or among 0 to 10 has no report. `foundcheck.py` reads the root of every reported partition off its first 30 labels and tests, for every orbit of the union and every root that is one of its largest restrictions, that the orbit was reported under that root: 2,964 pairs, all present.
13. **Revision 2 of version 8** (`hsearch8.cpp`, sha256 `d475ba4d…b21a`; revision 1 is `hsearch8_rev1.cpp`,
   `6f19fccd…9835`). Output-only changes (`hsearch8_rev1_rev2.diff`, 9 hunks): the option `-leafnear p q` (a
   scored partition is written to the leaf file iff its upper bound $13440H_5-\frac{141}{62}\cdot$(size bound of
   $\omega_5$) is above $\tau-p/q$, plus every 1000th of the others per thread) and a summary line with the largest
   such upper bound over all scored partitions. Gates of revision 2: $d=4$, $\tau=4760$ ground truth as in item 9 (orbit file identical, kernel classes equal, 4,974 re-computations of $A_S$, 0 failures); planted replay 218 of 218; the complete run at $\tau=4754$ with `-leaves -leafnear 1 2` has every per-root line and counter identical to the revision 1 run (these three with a build of the same source text under another file name, whose code and data sections are byte-identical to the kit binary); kit binary (sha256 `874a9bd6…41ca`) from a fresh unzip of `literature/hsearch8-kit-v2.zip`: root 0 in list mode gives the root line, the 19,260 reports and the 424 orbits of item 12. The two-sided leaf test of item 7 with the kit binary: all ten runs agree with the exact values (`gamma5_test_hsearch8_rev2.log`).
14. **Checks of other agents' orbit files with these tools** (computed; not part of any result of Section 1; the
   files are data of the solvers, reductions and designs agents, no code of theirs was read).
   `orbcheck` (`orbcheck.cpp`, `orbcheck.py`: exact $13440H_5$ and $\omega_5$ from the definitions against the columns
   of the file, pair-freeness, $\mathcal K>f$, 2-blindness with a top in the sense of Section 4.9 of
   `reductions/d6-shallow-addenda.md` over all 1,240 planes, canonical forms and stabiliser orders by `d5canon`;
   a Python reference recomputes a sample) on the solvers engine's lists at $f_1$ (1,161 lines, sha256
   `7be170e9…17dc`) and at $f_4=9395193/1984=4735.4803$ (49,365 lines, `orbits5.txt` sha256 `a12fee3c…fe37` of
   `solvers/lists/d5list_tau9395193_1984_run1_runner11.zip`): every line is pair-free, its values equal the
   columns, $\mathcal K>f$ (at $f_4$ from $18790785/3968=4735.5809$ to $2351283/496$), the canonical forms are all
   distinct, stabiliser orders and orbit sizes equal the columns, the masses are 9,234,964,480 and 466,392,371,200
   labelled partitions, and every representative is top-blind for exactly one plane. The list at $f_4$ has five
   levels of $13440H_5$ ($147105/31$, $294105/62$, $588105/124$, $147000/31$, $587895/124$ with 1,161, 3,444, 292,
   33,090 and 11,378 orbits), and its part above $f_1$ is the 1,161 orbits of item 12 (`listcmp_f4_above_f1.log`).
   **Completeness of the list at $f_4$ is not tested by this**: my engine has enumerated a list only at $f_1$.
   `ntbcheck.py` on two files of orbits that are not top-blind: `non-top-blind-orbits-K4729.txt` of
   `designs/tests/non-top-blind-orbits-K4729.zip` (sha256 of the text `dbd530ca…9ab5`; 3,422 lines, 654 with
   $\mathcal K>4730$, largest $\mathcal K=1173333/248=4731.1815$) and `reductions/non-top-blind-d5-known.txt` (sha256
   `09246ea9…ab05`; 119 lines): canonical forms distinct, pair-free, exact $\mathcal K$, $13440H_5$, $\omega_5$,
   block counts and sizes, "not top-blind", the number of 2-blind planes, stabiliser orders, orbit sizes and the
   hyperplanes whose restriction is top-blind at level 4: no mismatch on any line; the 31 hyperplane values agree
   on every line except that one line of the second file prints a half-integer value without its fraction
   (`tb_check.log`, the earlier check of that file, counts this line as a mismatch and therefore ends with
   "PROBLEMS"; `ntbcheck_known_current.log` identifies it as the print format).
   That these files contain *every* such orbit is not tested by this. `tb_check.py`: the 8 tops of the table of
   Section 4.9 are exactly the perfect matchings of the six classes of a plane that pair classes of different
   types, and the rule used in `orbcheck` accepts exactly these 8 of the 203 partitions of the six classes; on
   examples (1,000 nodes of top-blind partitions, 1,605 random completions; 150 nodes over all planes) a
   top-complete node has only top-blind completions for the same plane.
## 7. Files (`literature/d5-engine-code-logs.zip`)

- `hsearch2.cpp` (version 2; the runs 4760 to 4752 were made with the revision `hsearch2_rev1.cpp`, which differs
  from it only by the test option `-nobounds`), `hsearch6.cpp` (version 6, revision 2; `hsearch6_rev1.cpp` is
  revision 1, without the output option `-leaves`; the runs made with each revision are identified by the
  hashes in the hash files and in the kit), `hsearch3.cpp`, `mklist.cpp`, `mklist2.cpp`, `plantcheck.py`,
  `omega4.py`, `omega5.py`, `gamma5_test.py`, `leafcheck.py`, `run_ladder*.sh`, `gen_d5engine_doc.py`;
  `hsearch7.cpp` (version 7), `hsearch8.cpp` (version 8, revision 2), `hsearch8_rev1.cpp` (revision 1, the binary of kit v1), `hsearch8_rev1_rev2.diff`,
  `mklist3.cpp` (reduced lists), `mosc_table.py` (the oscillation table), `d5canon.cpp`, `d5canon_test.py`, `listreduce.py` (found files to orbits, exact values, masses),
  `listcmp.py`, `listcmp_root0.py` (comparison with an orbit list of the solvers engine), `collect_runs8.sh`.
- `literature/hsearch8-kit-v1.zip` with `literature/hsearch8-runbook.md` (threshold 4742, revision 1) and `literature/hsearch8-kit-v2.zip` with
  `literature/hsearch8-kit-v2-runbook.md` (list mode and the threshold $2351283/496$, revision 2; `run.sh`, `each.sh`, `parts.sh`, `check_shards.py`, `leafcheck.py`).
- `literature/hsearch6-kit.zip` and `literature/hsearch6-runbook.md`: the kit with which helper machines run
  root ranges of a threshold (`run.sh`, `check_shards.py`, which checks that the ranges cover every root exactly
  once with identical parameters and all "must be 0" counters at 0).
- List run and checks of orbit files: `listfinal.py` (collects all logs of the list run and runs the checks),
  `listsummary.py` (writes the result block of Section 1 from their logs, and claims completeness only if every
  check is clean), `foundcheck.py` (reports per root; the must/may rule of Section 5.5), `rootexpect.py`,
  `rootcost.py`, `orbcheck.cpp`, `orbcheck.py`, `orbcheck_test.py`, `ntbcheck.py`, `tb_check.py`; their logs in
  `logs/list/` and `logs/orbcheck_*.log`, `logs/ntbcheck_*.log`, `logs/tb_check.log`; the engine logs of the list
  run in `logs/runners8v2/` (the found and leaf files are in the zips of `literature/runs/`).
- Logs of every run of Section 1 (`hsearch2_5_tau*.log`, `hsearch6_5_tau*.log`) with one line per root, of the
  validation runs (`hsearch2_4_*.log`, `hsearch6_4_*.log`, `hsearch*_replay4745.log`, `plantcheck_*.log`,
  `hsearch3_*.log`, `gamma5_*.log`), logs returned by helper machines (`runners/`), hash files,
  `ladder_progress.txt`.

Reproduction of the first row: `g++ -O3 -march=native -std=c++17 -pthread -DDIM=5 -o hsearch2_5 hsearch2.cpp`;
`g++ -O3 -o mklist mklist.cpp`; `./mklist 4 F4760.orbits 11408506880 list4_4760.bin`;
`./hsearch2_5 list4_4760.bin F4760.orbits 4760`. Lists: `./mklist2 F4750.orbits 11391729664 list4_4753.bin`
(above 4753), `./mklist2 F4750.orbits 11384539428 list4_4750.bin` (above 4750). Two-floor runs:
`./hsearch6_5 list4_4753.bin F4740.orbits 4748 -gamma 589 2 -hybrid`; `./mklist2 F4740.orbits 11374952448 list4_4746.bin`,
`./hsearch6_5 list4_4746.bin F4740.orbits 4746 -gamma 589 2 -hybrid [-roots lo hi] [-leaves prefix]`.
Options: `-gamma p q`, `-tauden q`, `-roots lo hi`, `-shard M r` (first-level tasks with index $\equiv r$ mod $M$),
`-threads n`, `-fpr rounds`, `-checkpen n`, `-hybrid`, `-leaves prefix`, `-replay file`, `-allowfloor -noabort -nobounds` (tests only).
