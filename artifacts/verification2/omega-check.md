# Verifier 2: the oscillation form (Corollary S8), Lemma O, and the lower bound for $\omega_5$ on top-blind partitions (statement ($\Omega$2))

Author: Verifier 2 (independent check; own programs, exact arithmetic only). Version 2, 2026-11-12 (version 2: Sections 8a, 8b, 8c added; Sections 0 to 8 unchanged except three rows of the verdict table).
Labels: **proven** (I re-derived the proof), **computed (exact)** (my own program, integers or fractions only), **data** (a file of another agent used as input, not as evidence), **not checked**.

Units: $13440\,H$. $M=\frac{2351283}{496}$, $\kappa_5=\frac{141}{62}$, $\kappa_6=\frac{103}{186}$, $K_d=13440H_d-\kappa_d\,\omega_d$.

## 0. Verdicts

| object | verdict |
|---|---|
| `reductions/d6-shallow-addenda.md` text version 9, Section 4.13: Lemma O | **VERIFIED** (proven) |
| the same section: reduction of ($\Omega_f$) to ($\Omega$1) and ($\Omega$2) | **VERIFIED** (proven) |
| the same section: Corollary S8 | **VERIFIED** as a proof, given (MAX), (CERT$'_f$) with (QBD), (T19), (T178) at 4725 and ($\Omega_f$) |
| the same section: the numbers and the table of known values of $\omega_5$ | **VERIFIED** (computed (exact), own evaluator) |
| `structure/omega-lower-bound.md`: Theorem O | **VERIFIED** (proven; derived by me before I read the note) |
| the same note: Proposition O2 (the enumeration) | **VERIFIED** (computed (exact), own program; all counts and all 1,940 value pairs agree) |
| the same note: Corollary O3 and the statement ($\Omega$2) | **VERIFIED**: for pair-free top-blind $Q$ of level 5, $\omega_5(Q)\ge\frac{29}{16}$ if $K_5(Q)>\frac{4673313}{992}$, in particular above the floors 4724 and $\frac{4686459}{992}$; $\omega_5(Q)\ge\frac{27}{16}$ always |
| the same note, Section 5: the form in which only the member with $K_5>\tau$ needs the bound | **VERIFIED** (proven) |
| addenda text version 10, Section 4.13 (diff-read) | no statement changed; the new Remark on ($\Omega_\tau$) and the row for $f=\frac{4686459}{992}$ **VERIFIED** (Section 8a) |
| predicted recorded set of run I (structure agent), 141,511 orbits | values, kinds, inequivalence and one-label closure: all tests pass (Section 8b; a rehearsal, not a certificate) |
| `structure/after-4725.md`, Section 1.4: $\max H_5=\frac{1401}{3968}$ | **VERIFIED** as a proof, given (CERT$'_f$) of run A and $\max H_4=\frac{57}{160}$ (Section 8c) |

No error and no gap was found. Corollary S8 gives a bound only together with a run: (CERT$'_f$), (QBD) and ($\Omega$1) on the recorded set of that run are not checked here (Section 9).

## 1. Files checked (sha256 confirmed on my copy)

| file | sha256 |
|---|---|
| `reductions/d6-shallow-addenda.md`, text version 9 (204,729 bytes) | 503daf3a528b021c0212e15d97de492da78df2519e2c87ee9584d1324addc69b |
| `structure/omega-lower-bound.md` (18,603 bytes) | bac3632e2ed8a60ab46c3aae8be36b41b4df66b18026a1321118798374e38e39 |
| `structure/omega-lower-bound.zip` (only `pairs.txt` and the logs were used, as data) | 9fd8e1f87ebccac62dc4cd37d91f58b728b668e71fcfb3c335d587fd9b335594 |
| `reductions/d6-feasibility.md` (Section 1 and Theorem 1; 32,744 bytes, unchanged since my overview audit) | 0fbe0ac28bc2be975cdf38eecb037530d39dcb3139ac35db34b67c3397630d26 |

## 2. Lemma O (**proven**)

Statement: for $g(a,b)=(La,\ b+u\cdot a+s)$, $L$ linear and bijective, $\omega_d(g(P))=\omega_d(P)$; the same for the identification of a restriction $P|_T$ with a partition of level $d-1$.

Re-derived. $g$ maps blocks to blocks, so $g(U)$ is a kept set of $g(P)$ with the same law. $(La,1)\in g(U)$ iff $(a,1+u\cdot a+s)\in U$, so $f_{g(U)}(La)=(-1)^{u\cdot a+s}f_U(a)$ and $g^{g(U)}_{L(S)}(y)=(-1)^s\,g^U_S(L^{\mathsf T}y+u)$. The oscillation is $\frac12(\max-\min)$, unchanged by a sign and by a bijection of the points; $L$ permutes the hyperplanes of the coefficient space. For a transport $B:\mathbb F_2^{d-1}\to T$, $(Ba')\cdot x=a'\cdot B^{\mathsf T}x$ and $B^{\mathsf T}$ maps the points onto $\mathbb F_2^{d-1}$, so the functions $g_{W'}$ take the same values; a shift of $b$ on the level $d-1$ side is the first part. The global exchange $s=1$ is included, and it is a symmetry of $H_d$ as well (the complement of a kept set has the same law, and exactly $m-1$ labels cover every point).

Test, **computed (exact)** (`omega_known.py`): 2,000 known orbits, one random map each: $\omega_5$, $H_5$ and the number of blocks unchanged in all 2,000.

## 3. Corollary S8 (**proven**, given its inputs)

Statement: $f<M$; (MAX); (CERT$'_f$) with (QBD); (T19), (T178) at 4725; ($\Omega_f$): $\omega_5(Q)\ge\omega_*$ for every pair-free $Q$ of level 5 with $K_5(Q)>f$. Then $K_6(P)\le\tau$ for every pair-free $P$ of level 6 and every $\tau\ge\max\big(4725-\frac{103}{186}\omega_*,\ \frac{M+62f}{63}\big)$, and $V_2\le\tau/13440$.

Points checked.

1. *The two-member step* uses only Lemma 1(b) of `d6-light.md`, (MAX) and $\tau\ge\frac{M+62f}{63}$: with at most one hyperplane above $f$, $K_6(P)\le\frac{M+62f}{63}\le\tau$. Unchanged from Corollary S7 (verified in `verification2/theorem-D-check.md`, Section 6a).
2. *Every case of the case analysis ends with $13440H_6(P)\le4725$*, a statement without $\tau$, without $f$ and without an oscillation term: Theorem W2 is stated for $13440H_6$; the 19 trees and the trees of the 1,013 children certify "$13440H_6(P)\le4725$ for every pair-free completion" (my checkers `treechk2` to `treechk5`: rule (D) bounds $3360+\frac{160}3\mathbb E\max\hat f$, rule (R) is Theorem R, a bound on $13440H_6$; rules (F), (L), (S) are case splits and symmetry). Theorems PP, UV, D are statements about kinds of restrictions; a floor does not occur in them. So W2, the 19 trees and the 1,013 trees are reused unchanged at 4725 for any floor $f<M$, as long as (QBD) holds for the recorded set of that floor.
3. *The last line.* $\omega_6(P)\ge\omega_5(P|_{T_0})$ is Theorem 1 of `d6-feasibility.md` (re-derived in my overview audit: $g_{W\cap T}$ is an average of two translates of $g_W$; the trace of the keep pattern on $T$ has the law of the keep pattern of $P|_T$). $P|_{T_0}$ is pair-free with $K_5>f$, so ($\Omega_f$) applies (by Lemma O the choice of the transport does not matter). With $\kappa_6\ge0$: $K_6(P)=13440H_6(P)-\kappa_6\omega_6(P)\le4725-\kappa_6\omega_*\le\tau$.
4. *No double use of the oscillation term.* In case "at most one member above $f$" the term is consumed by Lemma 1(b); in case "two members" $K_6$ is bounded directly by its definition. The two cases are disjoint and each bounds the same quantity $K_6(P)$.
5. *$V_2\le\tau/13440$*: Lemma 1(a) of `d6-light.md` with the same $\kappa_6$ (verified in `verification2/d6-light-check.md`).
6. *Reduction of ($\Omega_f$).* By (CERT$'_f$) a pair-free $Q$ with $K_5(Q)>f$ is top-blind or the image under $G_5$ of a recorded partition; with Lemma O, ($\Omega_f$) follows from ($\Omega$1) (exact $\omega_5$ of one representative of every recorded orbit) and ($\Omega$2) (a theorem on top-blind partitions). ($\Omega$1) may be restricted to recorded partitions with $K_5>f$. It is not one-sided: no recorded orbit may be left out.

Test of Theorem 1, **computed (exact)**: 300 level-6 partitions with a known orbit planted on one hyperplane and the other 64 labels placed at random: $\omega_6<\omega_5$ of a restriction in 0 cases.

**Numbers, computed (exact)** (`s8_numbers.py`). $\frac{M+62f_0}{63}=4725$ for $f_0=\frac{145295517}{30752}$.

| $f$ | $\frac{M+62f}{63}$ | $\omega_*$ needed for $\tau$ to be this value | $\tau/13440$ |
|---|---|---|---|
| 4724 | $\frac{147623731}{31248}=4724.261745$ | $\frac{23069}{17304}=1.333160$ | $\frac{147623731}{419973120}=0.351508$ |
| $\frac{4686459}{992}=4724.253024$ | $\frac{878759}{186}=4724.510753$ | $\frac{91}{103}=0.883495$ | $\frac{125537}{357120}=0.351526$ |
| $\frac{18899}4$ | $\frac{147646795}{31248}=4724.999840$ | $\frac{5}{17304}$ | $0.351562$ |

The rows of the addenda for $\omega_*=\frac{25}{16}$ ($\frac{14059025}{2976}$, equality at $f=\frac{290536959}{61504}$) and $\omega_*=\frac74$ ($\frac{3514679}{744}$, $f=\frac{145265235}{30752}$) agree.

**Known values of $\omega_5$, computed (exact)** with my evaluator `ev` on the structure agent's orbit files (data), 76,272 lines (`omega_known.py`):

| file | orbits | $K_5$ from ... to | smallest $\omega_5$ | attained at |
|---|---|---|---|---|
| B\*, upper file | 4,153 | $\frac{18764775}{3968}$ to $\frac{1173333}{248}$ | $\frac74$ | 8 orbits, $K_5=\frac{1173333}{248}$ |
| B\*, lower file | 3,932 | $\frac{4687035}{992}$ to $\frac{9380085}{1984}$ | $\frac{25}{16}$ | 10 orbits, $K_5=\frac{4687035}{992}$ |
| kind D, $K_5>4725$ | 30,651 | $\frac{4688139}{992}$ to $\frac{1172211}{248}$ | $\frac94$ | 1,350 orbits, $K_5=\frac{1172211}{248}$ |
| kind D, $\frac{18899}4<K_5\le4725$ | 37,536 | $\frac{9373905}{1984}$ to $\frac{18748797}{3968}$ | $\frac{143}{64}$ | 624 orbits |

All four rows of the addenda are reproduced. In addition: among the B\* orbits with $K_5>4725$ the minimum is $\frac{55}{32}$.

## 4. The formula for top-blind partitions (**proven**; Theorem O of the structure agent's note)

I derived the formula before the note was published; the note's proof (its steps (1) to (7)) was then read line by line and is correct. My derivation, in short. By $G_5$ (Lemma O) the plane is $\{\eta=0\}$ with $x=(\xi,\eta)$, $\xi\in\mathbb F_2^2$, $\eta\in\mathbb F_2^3$. A class is the set of 8 labels that cover a given pair of points of the plane; the sum of their signs is $8\,[\eta=0]\,q(\xi)$, $q=\pm1$. For a keep pattern $z$ of the top blocks $X_0,X_1,X_2$ the class labels contribute $8\,[\eta=0]\,Q_z(\xi)$; $Q_z=0$ for $z=000,111$, and for the six other patterns $Q_z$ takes the values $2,0,0,-2$ on the four points (for every one of the 8 tops: a top block holds two classes of different types). Let $h_U(\eta)$ be the contribution of the kept sub-labels, $|h_U|\le7$.

- $z\ne000,111$: the maximum of $\hat f_U$ is $16+h_U(0)$. For a hyperplane $t^\perp$ the function is the average of $\hat f_U(x)$ and $\hat f_U(x+t)$. If $t$ is the difference of the points with $Q_z=\pm2$, the class part cancels and the oscillation is $\mathrm{osc}(h_U)=\frac12(\max h_U-\min h_U)\le7$. For the two other $t$ in the plane directions and for the 28 $t$ outside them, the values $\pm8$ plus a common constant occur, so the oscillation is at least 8. Hence the minimum over the 31 hyperplanes is exactly $\mathrm{osc}(h_U)$.
- $z=000,111$: $\hat f_U=h_U$; the 3 hyperplanes with $t$ in the plane directions give $\mathrm{osc}(h_U)$, the 28 others give the oscillations of the 7 hyperplanes of the level-3 instance, which are not larger. The minimum is the level-3 minimum.
- Expectations: every sub-label is kept together with "$z\ne000,111$" with probability $\frac38$, and the two labels of a direction have opposite signs, so $\mathbb E[\mathbf 1_{z\ne000,111}h_U(0)]=0$. Given $z\in\{000,111\}$ the kept sub-labels have the law of a kept set of $R$ (the trace $P$ with the blocks that come from the top blocks merged). $\mathbb E\,\mathrm{osc}(h_U)=\mathbb E\max h_U$ by the complement symmetry.

Result, for $Q$ pair-free or not:
$$13440\,H_5(Q)=\frac{144480+840\,\mathbb E(R)}{31},\qquad\omega_5(Q)=\mathbb E(P)-\tfrac14\mathbb E(R)+\tfrac14\,\omega_3(R).$$

**"Top-blind" is the same class in the note, in the addenda and in the runs.** The note: three different blocks $X_0,X_1,X_2$ with every class label in $X_{t(\text{class})}$, $t$ a map from the six classes to $\{0,1,2\}$ with two classes of different types on each value. Section 4.9 of the addenda: (i) each class in one block, (ii) two classes share a block iff they are a pair of the top, a top being a partition of the six classes into three pairs of different types. These are the same statement. It is the class that (CERT$'_f$) leaves unrecorded, and the class of completions of the nodes that rule (TB) closes (Lemma TB; my check of the engine's node test is in `verification2/theorem-D-check.md`, Section 9). My `rectest` (my implementation of Section 4.9) calls all 25,804 partitions constructed in Section 6 top-blind.

## 5. The enumeration (**computed (exact)**, `tbomega.cpp`)

Every pair-free top-blind $Q$ gives a pair $(P,S)$: $P$ a pair-free partition of the 14 labels of level 3, $S$ the set of blocks of $P$ that come from the top blocks ($|S|\le3$; $|S|=1$ gives the same $R$ as $S=\varnothing$); conversely every such pair comes from a pair-free top-blind $Q$. My program enumerates **all** pair-free partitions $P$ as restricted growth strings, without symmetry reduction, and all $S$ with $|S|\in\{0,2,3\}$. Per $P$: the kept label set of each of the $2^k$ keep patterns, two tables over the 16,384 label sets (max minus min of $h$; the minimum over the 7 hyperplanes), sums over the patterns that contain $S$ (the patterns that are constant on $S$ are these and their complements). Integers only: $B=2^{16}\mathbb E(R)$, $\Omega=2^{18}\omega_5$, $K_5=\big(8(144480\cdot65536+840B)-141\,\Omega\big)/16252928$. Run time 50 seconds.

| | mine | the note |
|---|---|---|
| pair-free partitions of the 14 labels | 65,766,991 | 65,766,991 |
| pairs $(P,S)$ over all of them | 3,474,808,418 | not stated |
| distinct value pairs $(13440H_5,\omega_5)$ | 1,940 | 1,940 |
| orbits under $G_3$ (partitions that are the smallest of their 2,688 images; counted separately) | 27,329 | 27,329 |
| pairs $(P,S)$ over the orbit minima | 1,456,597 | 1,456,597 |
| distinct value pairs over the orbit minima | 1,940 | 1,940 |

My table `tb_pairs.txt` equals the note's `pairs.txt` (data) as a set of pairs, and the number of configurations over the orbit minima agrees on all 1,940 lines. Two runs of my program give identical tables. The largest $K_5$ is exactly $M$ (with $13440H_5=\frac{147105}{31}$).

**The minimum of $\omega_5$ over the pair-free top-blind partitions with $K_5>f$** (`tb_analyze.py`):

| $f$ | smallest $\omega_5$ | attained at $K_5$ |
|---|---|---|
| $\frac{18803685}{3968}\le f<M$ | $\frac{17}8$ | $M=4740.489919$ |
| $\frac{146859}{31}\le f<\frac{18803685}{3968}$ | $\frac{135}{64}$ | $\frac{18803685}{3968}=4738.831905$ |
| $\frac{4692909}{992}\le f<\frac{146859}{31}$ | $2$ | $\frac{146859}{31}=4737.387097$ |
| $\frac{18758619}{3968}\le f<\frac{4692909}{992}$ | $\frac{31}{16}$ | $\frac{4692909}{992}=4730.755040$ |
| $\frac{4686471}{992}\le f<\frac{18758619}{3968}$ | $\frac{121}{64}$ | $\frac{18758619}{3968}=4727.474546$ |
| $\frac{4673313}{992}\le f<\frac{4686471}{992}$ | $\frac{29}{16}$ | $\frac{4686471}{992}=4724.265121$ |
| $f<\frac{4673313}{992}$ | $\frac{27}{16}$ | $\frac{4673313}{992}=4711.001008$ |

This is the table of Section 3 of the note, row by row. In particular:

- $K_5>4724$: $\omega_5\ge\frac{29}{16}=1.8125$ (1,107 value pairs above 4724); needed for the bound at $f=4724$: $\frac{23069}{17304}=1.3332$.
- $K_5>\frac{4686459}{992}$ (the floor chosen for run I): $\omega_5\ge\frac{29}{16}$; needed: $\frac{91}{103}=0.8835$.
- no condition: $\omega_5\ge\frac{27}{16}$; no value pair at all lies below $\frac{23069}{17304}$.

Also recomputed from my table: the nine pairs with $K_5>4724$ and $\omega_5<2$ listed in the note; the minima per level $s=896H_3(R)=324,322,321,320,319,318$: $\frac{17}8,\frac{135}{64},\frac{281}{128},2,\frac{273}{128},\frac{67}{32}$; for $315\le s<318$ the minimum is 2.

## 6. The table against the definition at level 5 (**computed (exact)**)

My evaluator `ev` computes $H_5$ and $\omega_5$ from the definition (all kept sets, 32 points, 31 hyperplanes) and knows nothing of planes.

1. `tb_formula_test.py`: 700 random configurations (450 pair-free, 250 not; $|S|=0,1,2,3$; random top among the 8; random assignment of $S$ to the top blocks; then a random map of $G_5$) against a separate implementation of the formula in Python with fractions: 0 differences. The 360 pair-free cases with $|S|\ne1$ all have their pair in `tb_pairs.txt`.
2. `tb_examples.py`: the program writes one example configuration for each of the 1,940 value pairs and every 150,000-th configuration of each thread (23,164). For all 25,104 the partition $Q$ is built and evaluated by `ev`: 0 differences with the values of the C++ program; all 25,104 are pair-free.
3. End to end with a certified list (`tb_analyze.py`): the 49,365 orbits above $f_4=\frac{9395193}{1984}$ (the list behind the bound 0.352348; complete, all top-blind) have 112 distinct pairs $(13440H_5,\omega_5)$ by `ev`; the table has exactly these 112 pairs above $f_4$ (none missing on either side), and the minimum of $\omega_5$ is 2 in both.

## 7. Section 5 of the note (**proven**)

If every pair-free $Q$ with $K_5(Q)>\tau$ that is top-blind or recorded has $\omega_5(Q)\ge w$, and $\tau\ge\frac{M+62f}{63}$, then $K_6(P)\le\max(\tau,4725-\frac{103}{186}w)$. Checked: $K_6(P)>\tau$ gives $\sum_TK_5(P|_T)>63\tau$, so one member has $K_5>\tau$, and the 62 others sum to more than $63\tau-M\ge62f$, so a second one has $K_5>f$; the first also has $K_5>\tau>f$. The case analysis gives $13440H_6(P)\le4725$, and Theorem 1 is applied to the member with $K_5>\tau$. This is slightly stronger than Corollary S8 as written (the bound on $\omega_5$ is needed only above $\tau$, not above $f$).

## 8. The three representatives of the new kind (**computed (exact)**)

For the three strings sent by the orchestrator (11 orbits found by the structure agent at $K_5=\frac{4686459}{992}$): my evaluator gives $13440H_5=\frac{293265}{62}$, $\omega_5=\frac{41}{16}$, $K_5=\frac{4686459}{992}$ on all three; pair-free; 7, 7 and 8 blocks; 19 of the 31 restrictions have $13440H_4=4774$; pairwise inequivalent under $G_5$. My `rectest`: none of the three kinds (not top-blind, not $\bar Q$, not kind D). With the strict floor $f=\frac{4686459}{992}$ these orbits are not above the floor.

## 8a. Addenda text version 10 (sha256 caefa4d4...a9d6): diff-read of Section 4.13

No statement changed against version 9. Lemma O with its proof, ($\Omega_f$), ($\Omega$1), Corollary S8 with its proof, the input table and the table of known values are word for word the same. New, and checked:

- the table row $f=\frac{4686459}{992}$ ($\frac{878759}{186}$, $\frac{91}{103}$, $\frac{125537}{357120}$): equal to my numbers of Section 3;
- the Remark on ($\Omega_\tau$) (**proven**): Lemma 1(b) gives a hyperplane with $K_5>\tau>f$, which may be taken as $T_0$; this is the statement of Section 7 above;
- the citation of Corollary O3 states what Section 5 above confirms;
- the paragraph on run I: its arithmetic recomputed exactly ($K_5=4724.5494$, $4724.4073$, $4724.2651>f$ and $4724.1230<f$ on the level $\frac{146580}{31}$; $\frac{9373059}{1984}$ on the level $\frac{293265}{62}$; $\frac{4686471}{992}$ is $\frac{12}{992}$ above $f$). Its statements on the probe file, **computed (exact)** with my programs (`valcols.py`; `solvers/runs/runI_probe_orbits.zip`, sha256 19922c1b...cdf7, **data**): `runI_probe_new_orbits.txt`, 1,787 lines: columns $K_5$, $13440H_5$, $\omega_5$ against `ev`: 0 mismatches; kinds $\bar Q$ 159, D 1,628, none without a kind; $K_5$ from 4724.1230 to 4724.7150; smallest $\omega_5$ $\frac{27}{16}$ (10 lines, $K_5=\frac{4686753}{992}$); 1,723 lines lie above the floor $\frac{4686459}{992}$ ($\bar Q$ 95, D 1,628), 64 below, none at the floor. The file of all 5,474 probe orbits: 0 mismatches, $\bar Q$ 214, D 5,260.

Not checked: that kind E has exactly 11 orbits; the probe covers two roots only.

## 8b. Rehearsal on the predicted recorded set of run I (**computed (exact)**; a refutation test, not a proof of completeness)

`structure/expected-runI.zip` (sha256 39b785cf...a59b; **data**), file `expected_recorded_f4686459_992.txt` (sha256 4bf6c06f...0eea), 141,511 lines, strict floor $f=\frac{4686459}{992}$. With `valcols.py` and `recset.py ... --withD 1 --closure 1`:

- columns $K_5$, $13440H_5$, $\omega_5$ against `ev`: 0 mismatches; all pair-free; all $K_5>f$ (smallest $\frac{4686471}{992}$, largest $\frac{1173333}{248}$; 63 distinct values on five $H$-levels);
- kinds by `rectest`: $\bar Q$ 10,092, D 131,419 (each for exactly one plane), none top-blind, none without a kind; the kind column of the file agrees on all lines;
- pairwise inequivalent under $G_5$: 556,761 pairs with equal invariants, 0 equivalent;
- smallest $\omega_5$: $\frac{25}{16}$ on 10 lines ($K_5=\frac{4687035}{992}$), above the needed $\frac{91}{103}$;
- one-label moves: 54,396,503 neighbours evaluated, 2,794,230 above the floor, 983,404 distinct; 4,707 are top-blind; the other 978,697 are all equivalent under $G_5$ to a line of the set (an explicit group element found and re-applied for each); none outside the set; all 141,511 lines are hit.

So within one label move of the predicted set there is no partition above the floor without a kind. Kind E was not reachable by label moves from the other kinds either, so this says nothing beyond one move.

## 8c. By-product of `structure/after-4725.md` (sha256 4505a867...486f), Section 1.4: $\max H_5=\frac{1401}{3968}$ (**proven**, given its inputs)

Inputs: (CERT$'_f$) of run A at $f=\frac{1173333}{248}$ with an empty recorded set; $\max H_4=\frac{57}{160}$; $\max H_3=\frac{81}{224}$. The proof is correct.

- Pair-free $Q$ with $K_5>f$: top-blind, so $13440H_5=\frac{138600+23520H_3(R)}{31}\le\frac{147105}{31}$ (Theorem O (a)). My enumeration gives the largest $13440H_5$ over all top-blind configurations directly as $\frac{147105}{31}$, so this step does not need $\max H_3$ as an outside input.
- Pair-free $Q$ with $K_5\le f$: $13440H_5\le f+\frac{141}{62}\omega_5$ and $13440H_5\le4788-\frac{224}{31}\omega_5$. The second inequality is not new: it is the refined hyperplane average (F2) of `d6-feasibility.md` at level 5 ($13440\beta_5=\frac{13440}{1860}=\frac{224}{31}$) with $\max H_4=\frac{57}{160}$ for the restrictions, which are pair-free; (F2) was re-derived in `verification2/d6-light-check.md`, Section 8. 448 times the first plus 141 times the second: $13440H_5\le\frac{141\cdot4788+448f}{589}=\frac{86634996}{18259}=4744.783<\frac{147105}{31}$, margin $\frac{9849}{18259}$. The remark "for every certified floor $f<\frac{302841}{64}=4731.8906$" is right.
- Partitions with pairs: Lemma S0 (verified in `verification2/structure-theorem-check.md`). The value is attained ($13440\cdot\frac{1401}{3968}=\frac{147105}{31}$, the 58 orbits at $K_5=M$).

Test of (F2) at level 5, **computed (exact)** (`h5max_check.py`): 9,000 partitions (6,000 known orbits, 3,000 random), 0 violations, 8 equalities. Not checked by me: (CERT$'_f$) of run A and the value $\max H_4=\frac{57}{160}$. The rest of the note is planning and was not read as a proof.
## 9. Not checked

- (CERT$'_f$), (QBD) and ($\Omega$1) for run I or any other run below $\frac{18899}4$ (no recorded set received). ($\Omega$1) will be evaluated with `ev` when the set arrives.
- The structure agent's programs `omres.cpp`, `komega.cpp`, `frontier.py`; their outputs were used as data. Check 3 of the note (9,442,104 family-A representatives) was not repeated; Section 6 above replaces it for my purposes.
- The remarks of the note on B\* levels and on what a separate treatment of B\* members would give (its Section 5, second half), and `structure/after-4725.md`.
- Whether the 11 orbits of the new kind are all partitions without a kind above 4724; that is a matter of the run.

## 10. Programs and logs (`verification2/omega-check-code.zip`)

`tbomega.cpp` (enumeration; `tbomega OUT [threads [SAMPLEFILE STEP]]`), `tb_pairs.txt` (1,940 lines), `tb_samples.txt`, `tb_analyze.py`, `tb_formula_test.py`, `tb_examples.py`, `omega_known.py`, `s8_numbers.py`, `eval3.py` with the three strings, `valcols.py`, `recset.py` (Sections 8a, 8b), `h5max_check.py` (Section 8c), and their logs. The evaluator `ev.cpp`, `lib.py`, `cert_tests.py` and `rectest.cpp` are those of my earlier reports (`verification2/d6-light-check-code.zip`, `verification2/theorem-D-check-code.zip`); copies are included.
