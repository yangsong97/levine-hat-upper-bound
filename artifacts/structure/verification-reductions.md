# Checks of results of the reductions agent

Checker: structure agent. Two parts: Part 1, `reductions/computer-free-bound.md` ($V_2\le\frac{83}{224}$ without a computer): **correct**. Part 2, `reductions/d6-feasibility.md` (inherited oscillation term, $V_2\le\frac{9557}{26880}$, option $\Gamma>224$ for the $d=5$ engine): **Sections 1 to 5 correct**. Scripts and logs named below are in `structure/code-and-data.zip`.

---

# Part 1. Check of `reductions/computer-free-bound.md`: $V_2\le\frac{83}{224}$ without a computer

Checker: structure agent. Version checked: the file as published on 2026-11-12 (10,638 bytes).

## Verdict

**The proof is correct.** I re-derived every step by hand and found no gap. The theorem as stated holds: $H_D(P)\le\frac{83}{224}$ for every $D\ge3$ and every partition $P$, hence $V_2\le\frac{83}{224}=0.370535\ldots$ by the hint lemma at $D=3$. The argument uses no computation. The machine checks below are mine, independent of the author's, and only a safeguard.

## Step by step

| Step | Claim | Check |
|---|---|---|
| Lemma 1(i) | $H_D(P)=\frac14+\frac1{8(m-1)}\sum_ar(a)$, $r(a)=2\,\mathbb E[f_z(a)\chi_a(X(z))]$ | Correct. $c_U(x)=\frac{|U|}2+\frac12\sum_af_z(a)\chi_a(x)$; $|U|$ does not depend on $x$; $\mathbb E|U|=\frac n2$; $n=2(m-1)$. |
| Lemma 1(ii) | $r(a)=1-4\Pr[\mathrm{Err}_a]$ for a non-loop, $0$ for a loop | Correct. A non-loop is active with probability exactly $\frac12$ because its two labels are in different blocks. |
| Lemma 2(a) | $\Pr[T^-]=\frac12\Pr[T]$ | Correct. Complementing all bits reverses every $f_z(d)$, hence the product of three of them. |
| Lemma 2(b) | $T^-\subseteq\mathrm{Err}_a\cup\mathrm{Err}_b\cup\mathrm{Err}_c$ | Correct, from $\chi_a\chi_b\chi_c\equiv1$ on a line. No property of $X$ is used. |
| Lemma 2(c) | $\Pr[T]\ge\frac18$ unless the line is a triangle line | Correct. The only odd cycle available to a loopless multigraph with three edges is a triangle; a bipartite graph with $v$ vertices, $c$ components and no isolated vertex has $2^c$ proper colourings and at least $v-c$ edges. |
| Lemma 2 | $r(a)+r(b)+r(c)\le\frac{11}4$ for a non-triangle line | Correct: union bound, then (a), (b), (c); the loop case gives $\le2$. |
| Lemma 3 | at most 4 triangle lines in a Fano plane | Correct. The claim (three triangle lines through a point exclude every other one) is right in all three cases of $|S\cap\{i,j\}|$; otherwise $3t\le14$. |
| Section 5, $D=3$ | $\sum_{a\ne0}r(a)\le\frac{27}4$, $H_3\le\frac14+\frac{27}{224}$ | Correct: $3\sum r\le3t+\frac{11}4(7-t)\le\frac{81}4$ with $t\le4$. |
| Section 5, $D\ge3$ | averaging over 3-dimensional subspaces | Correct. Lemmas 2 and 3 only involve the edges of the directions of the subspace and the identity $\chi_a\chi_b\chi_c=1$, both available in any dimension; $7N_3=(m-1)\nu$. |
| Use of (U) | $V_2\le\max_PH_3(P)$ | This is the published hint lemma of Buhler et al., re-proved in `reductions/hint-framework.md` and by the literature agent. |

Relation to `structure/blindness-notes.md`: $r(a)$ is $\rho_X(a)$ of Proposition D1 for A's best reply, and Lemma 2 is the quantitative form of Lemma F ($\rho=1$ on a whole line forces a triangle). The proof here is self-contained; it does not need D1, the extended game or the sandwich.

The hypothesis $D\ge3$ is necessary: $\max H_2=\frac38>\frac{83}{224}$.

## Independent machine checks (not part of the proof)

- `fano_all.cpp` **[computed]**: all $190{,}899{,}322$ set partitions of the 14 labels of the $D=3$ instance; number of triangle lines $0,1,2,3,4$ occurs $171{,}512{,}850$; $17{,}944{,}808$; $1{,}404{,}480$; $17{,}920$; $19{,}264$ times; never 5 or more. This is a complete verification of Lemma 3 (every assignment of loops and block pairs to the 7 directions comes from such a partition).
- `check_computer_free.py` **[computed]**, exact fractions: 238 partitions ($D=3,4$: random, the constructions $P_3,P_4$, 40 near-optimal $D=3$ orbits, 6 optimal $D=4$ orbits), three different tie-breaking rules for $X(z)$. Lemma 1(i) holds exactly on all; $r\le1$; on all 8,946 lines $r(a)+r(b)+r(c)\le3-2\Pr[T]$ (resp. $\le2$ with a loop), and a loopless line has $\Pr[T]=0$ exactly when it is a triangle line; every 3-space has $\sum r\le\frac{27}4$ (largest value found $\frac{25}4$, the true maximum) and at most 4 triangle lines (4 occurs). 0 violations.

Logs: `logs_fano_all.txt`, `logs_check_computer_free.txt` in `structure/code-and-data.zip`.

## Remarks for the author (none affects the proof)

1. Two references do not resolve at the time of checking: `reductions/blindness-notes.md` (Remark 2) is not in the shared folder, and `sanity.py` (Remark 3) is not in `reductions/code.zip`. The numbers of Remark 2 ($0.3548$, $0.3683$) are therefore unchecked. (`reductions/blindness-notes.md` has appeared since; I have not checked it.)
2. Lemma 2(c): "a graph with $v$ vertices and $c$ components has at least $v-c$ edges" is used for the graph whose vertices are the blocks occurring in the three edges; this is what the text defines, so the step is fine.
3. The bound $3-2\Pr[T]$ is stronger than $\frac{11}4$ exactly when two of the three edges coincide ($\Pr[T]=\frac14$) or all three do ($\Pr[T]=\frac12$); when the three edges form a forest, $\Pr[T]=\frac18$. The theorem only uses the weakest case.

---

# Part 2. Check of `reductions/d6-feasibility.md` (inherited oscillation term; $V_2\le\frac{9557}{26880}$; the option $\Gamma>224$ for `d5glue`)

Checker: structure agent. Version checked: the file as published on 2026-11-12 (Sections 0 to 5 in full; Section 6 on the top three levels of family A only; Sections 7 and 8 not checked). I derived statements 1 to 3 from the orchestrator's summary before the file existed and then read the file line by line.

## Verdict

**Sections 1 to 5 are correct**: Theorem 1 (inheritance), Theorem 2, Corollary 3, the constants of Section 3, Corollary 4 with its consequences for the rules of the $d=5$ engine, and Proposition 5. In particular

- $V_2\le\max H_{10}\le\dfrac{9557}{26880}=0.3555432\ldots$ is **proven**, given the complete list of $d=4$ partitions above 4760 (291 orbits), and the 291 exact values of $\omega_4$ it needs are **confirmed by my own computation**;
- a run of `d5glue` with the oscillation coefficient $\Gamma\le\Gamma_D$ in place of 224, changed as listed in "Engine form" below, proves $V_2\le\max H_D\le\tau/13440$ when it reports no leaf.

No correction is needed. The numbers of Section 6 that I recomputed (top three levels of family A, 4,897 representatives) agree.

## Step by step

Notation of the file: $\omega_d(P)=\mathbb E_U\min_W\mathrm{osc}_W(U)$ over the $m-1$ hyperplanes of the level-$d$ coefficient space, $\beta_d=\frac1{2(m-1)(m-2)}$, $m=2^d$.

| Step | Claim | Check |
|---|---|---|
| (F2) | $H_d(P)\le\frac1{m-1}\sum_TH_{d-1}(P|_T)-\beta_d\,\omega_d(P)$ for every partition, $d\ge2$ | This is B3 of `structure/notes-limits-and-solvers.md` word for word: same $\mathrm{osc}_T$, same constant $\frac1{2(m-1)(m-2)}$, no pair-free hypothesis. $13440\cdot31\,\beta_5=224$. |
| (F3) | $\mathrm{osc}_{S'}(U)\le\mathrm{osc}_S(U)$ for subspaces $S'\subseteq S$ | Correct. $c^S_U=\frac12|U\cap\Lambda(S)|+\frac12g_S$ (checked from $\mathbf 1[a\cdot x+b=1]=\frac12(1-(-1)^b(-1)^{a\cdot x})$); averaging $g_S(x+v)$ over $v\in S'^\perp$ kills exactly the characters with $a\notin(S'^\perp)^\perp=S'$; an average of translates has range inside the range. |
| Thm 1 (i) | $\mathrm{osc}_{W'}$ inside the instance $T$ equals $\mathrm{osc}_{W'}(U)$ at level $d$ | Correct: for $a\in W'\subset T=t^\perp$ the count is constant on cosets of $\langle t\rangle$, and these cosets are the points of the instance $T$; the two ranges are over the same set of values. |
| Thm 1 (ii) | $\min_W\mathrm{osc}_W(U)\ge\min_{W'}\mathrm{osc}_{W'}(U\cap\Lambda(T))$ for every $U$ | Correct. Needs only: every hyperplane $W$ contains a hyperplane $W'$ of $T$ ($W\cap T$ if $W\ne T$, any $W'$ if $W=T$), then (F3). |
| Thm 1 (iii) | law of $U\cap\Lambda(T)$ | Correct. The blocks of $P|_T$ are the non-empty traces $B\cap\Lambda(T)$; different blocks of $P$ give different traces and are kept independently, so the traces are kept independently with probability $\frac12$. A block that meets $\Lambda(T)$ and its complement contributes its trace, kept iff the block is kept: still one fair coin per block of $P|_T$. Blocks disjoint from $\Lambda(T)$ do not enter. |
| Thm 2 | $H_d-c\,\omega_d\le\frac1{m-1}\sum_T[H_{d-1}(P|_T)-(c+\beta_d)\omega_{d-1}(P|_T)]$ | Correct: (F2), then Theorem 1 for each $T$ with the coefficient $c+\beta_d\ge0$. |
| Cor 3 | $\max H_D\le\max_Q[H_e(Q)-c\,\omega_e(Q)]$, $0\le c\le c_{e,D}$, $Q$ pair-free | Correct. $D-e$ applications of Theorem 2 at levels $D,D-1,\dots,e+1$ (all $\ge3$ as $e\ge2$) with $c=0,\beta_D,\beta_D+\beta_{D-1},\dots$; pair-freeness is assumed once at level $D$ (L1) and inherited by restrictions; lowering $c$ only weakens the bound because $\omega_e\ge0$. The same proof gives the average form $H_D(P)\le$ average over the $e$-dimensional subspaces $S$ of $H_e(P|_S)-c_{e,D}\,\omega_e(P|_S)$, which is what my numerical test uses. |
| Sec. 3 | constants | Recomputed with exact fractions: $13440\beta_j=32,\frac{224}{31},\frac{160}{93},\frac{160}{381},\dots$; $\Gamma_6=\frac{832}3$, $\Gamma_7=\frac{110624}{381}=290.351706$, $\Gamma_8=293.568010$, $\Gamma_9=294.367365$, $\Gamma_{10}=294.566618$, $\Gamma_{12}=294.628784$, limit $294.632924$; $\kappa_6=1.720430$, $\kappa_{10}=2.276343$. Hence $\Gamma=290$ is valid for $D\ge7$ and $\Gamma=\frac{589}2$ for $D\ge10$ (not for $D=9$). $13440\,c_{4,10}=9.502149>9.5$. The partial-fraction identity for the limit is right (not needed for any bound). |
| Cor 4 | $\mathcal K(Q)>\tau\Rightarrow13440H_5(Q)>\tau$ and $\sum_wh_w>31\tau+\Gamma\,\omega_5(Q)$ | Correct: $\sum_wh_w\ge31\cdot13440H_5+224\,\omega_5=31\,\mathcal K+(31\kappa+224)\,\omega_5$ and $31\kappa+224=\Gamma$. |
| Prop 5 | $V_2\le\frac{9557}{26880}$ | Correct, see below. |

## Engine form: what changes in `d5glue` and why each rule stays valid

Target set: pair-free $Q$ with $\mathcal K(Q)=13440H_5(Q)-\kappa\,\omega_5(Q)>\tau$, $\kappa=\frac{\Gamma-224}{31}$. I checked every rule of `solvers/README.md` Section 4 against this target.

| Rule | With $\Gamma$ | Why valid |
|---|---|---|
| G1 root | unchanged: roots are the list members with $h>\tau$, $f\le\tau$ | $\mathcal K>\tau$ implies $13440H_5>\tau$, so the best hyperplane has $h>\tau\ge f$. |
| G2 second hyperplane, kernel | normalisations unchanged; candidate filter $h_{16}+30h_1>31\tau+\Gamma\,\mathrm{OscLB}(\text{root})$; the assert of finding F1 becomes $h_{16}+30f\le31\tau+\Gamma\,\mathrm{OscLB}(\text{root})$ | $\sum_wh_w\le h_{16}+30h_{w_1}$ and Corollary 4. |
| G3 single-hyperplane rule, node test | $\sum_Ch+\sum_I\mathrm{cap}>31\tau+\Gamma\,\mathrm{OscLB}$ | Corollary 4 and $\mathrm{OscLB}\le\omega_5$ of every completion. |
| G4, G8 caps; clamps | unchanged | They bound $h_T$ only. |
| G6 direct bound, G9 penalty bound, any bound $B\ge13440H_5$ of all completions | cut iff $B-\kappa\,\mathrm{OscLB}\le\tau$ | $\mathcal K(P')\le B-\kappa\,\omega_5(P')\le B-\kappa\,\mathrm{OscLB}$. |
| G7 | unchanged | See the requirement below. |
| G5 leaves | above $\tau$ iff $31\cdot13440H_5-(\Gamma-224)\,\omega_5>31\tau$, exact $H_5$, exact $\omega_5$ | At a leaf all 31 hyperplanes are complete, so the sweep over the views of the complete hyperplanes is $\omega_5$ itself. A lower bound for $\omega_5$ must not be used here to declare a leaf "not above $\tau$" unless it is the exact value. |

Requirement on $\mathrm{OscLB}$ (unchanged from $\Gamma=224$, but now it also enters the comparisons of G6/G9): for every completion $P'$ in the subtree of the node, $\mathrm{OscLB}\le\omega_5(P')=\mathbb E_{U}\min_{w=1..31}\mathrm{osc}_{T_w}(U)$. The bound of L6(c) has this form (L6 was checked in the first pass, `structure/verification-solvers.md`; I have also read the sweep in the v2 source line by line, units and crediting are right; this will be recorded there together with the check of the v3 source). Two points for the implementation: (1) a partial sum of the sweep (early exit) is still a valid lower bound because every term is $\ge0$, but the value stored for the children must be relative to the correct number of blocks; (2) the value used with G6/G9 must be the one of the node or of an ancestor, never one computed under an assumption that the node does not enforce.

## Proposition 5: $V_2\le\frac{9557}{26880}$

Logic. Corollary 3 with $e=4$, $D=10$, $c=\frac{9.5}{13440}\le c_{4,10}$: $13440\max H_{10}\le\max_Q[13440H_4(Q)-9.5\,\omega_4(Q)]$ over pair-free $Q$. If $13440H_4(Q)\le4760$ the bracket is $\le4760$ since $\omega_4\ge0$. If $13440H_4(Q)>4760$, $Q$ is in one of the 291 listed orbits: the solvers' list (complete for pair-free partitions) and the literature agent's list (complete for all partitions) coincide above 4760 and all 291 orbits are pair-free; $H_4$ and $\omega_4$ are invariant under $G_4$ (linear maps and translations permute hyperplanes and points; the swap $b\mapsto b+1$ replaces every count by $|U_W|$ minus itself). The use of the list is correct.

**[computed]** `check_rung4.py` (mine, from the definition, exact; written before I saw `rung4.py`): for every orbit the list value of $H_4$ is reproduced, and

| $13440H_4$ | orbits | values of $\omega_4$ (number of orbits) | $\max(13440H_4-9.5\,\omega_4)$ |
|---|---|---|---|
| 4788 | 11 | $1$ (6), $\frac98$ (5) | **4778.5** |
| 4781 | 48 | $\frac{17}{16}$ (48) | 4770.906 |
| 4774 | 57 | $\frac{13}{16}$ (8), $\frac78$ (5), $1$ (24), $\frac98$ (19), $\frac{19}{16}$ (1) | 4766.281 |
| 4770.5 | 15 | $\frac98$ (9), $\frac{37}{32}$ (6) | 4759.813 |
| 4768.75 | 13 | $\frac98$ (13) | 4758.063 |
| 4767.875 | 11 | $\frac98$ (11) | 4757.188 |
| 4767 | 69 | $\frac{17}{16}$ (11), $\frac{35}{32}$ (30), $\frac98$ (18), $\frac{73}{64}$ (4), $\frac{37}{32}$ (6) | 4756.906 |
| 4765.25 | 34 | $\frac{35}{32}$ (26), $\frac{147}{128}$ (4), $\frac{37}{32}$ (4) | 4754.859 |
| 4763.5 | 33 | $\frac{17}{16}$ (15), $\frac{35}{32}$ (4), $\frac{71}{64}$ (4), $\frac98$ (8), $\frac{75}{64}$ (2) | 4753.406 |

Every entry of the author's table (orbit counts, minima, maxima, last column) is reproduced. Maximum $4788-\frac{19}2=\frac{9557}2$, hence $\frac{9557}{26880}$. Also reproduced: $c=\frac{224}{31}$ ($D=5$) gives $\frac{148204}{31}$ units, $0.3557124$; $D=6$ gives $0.3555844$. On the literature list above 4740 (4,451 orbits, 266 of them not pair-free) the maximum is the same 4778.5 and $\min\omega_4=\frac12$ (level 4760, a partition that is not pair-free; pair-free minimum $\frac34$), as stated in Section 6. A deeper $d=4$ list therefore does not improve this rung; the binding orbits are the six optimal ones with $\omega_4=1$.

Status of the bound against the board's three criteria: written proof (the author's, checked here), exact computation (author's `rung4.py`), independent re-check (this section, own code). Inputs it rests on: the refined average (verified by the literature agent), the hint lemma, and the $d=4$ list above 4760 (three sources).

## Independent numerical tests **[computed]** (`check_d6_feasibility.py`, exact; `logs_check_d6_feasibility.txt`)

- $d=3$ (300 random partitions) and $d=4$ (200), half of them pair-free: Theorem 1 for every hyperplane, its pointwise form for every kept set, Theorem 2 with $c=0$: 0 violations. Nested form $4\to2$ (average over the 35 two-dimensional subspaces, $c=\beta_3+\beta_4$) on 100 random $d=4$ partitions: 0 violations.
- $d=5$: 100 family-A representatives, 20 perturbed representatives, 20 random partitions: Theorem 1 for all 31 hyperplanes, pointwise form, Theorem 2: 0 violations.
- $d=6$: $P_6$ ($13440H_6=4725$, $\omega_6=\frac{81}{16}$): average over the 63 hyperplanes of $13440H_5-\frac{160}{93}\omega_5$ is $4730.92\ge4725$, maximum $4741.13$; six perturbations of $P_6$: 0 violations.
- $d=7$: $P_7$ ($13440H_7=4714.459$, $\omega_7=10.195$): average over all 2,667 five-dimensional subspaces of $13440H_5-\kappa_7\omega_5$ is $4724.68\ge4714.46$, maximum $4740.11$. Inheritance $7\to6$ on a sample of hyperplanes: 0 violations.
- $\mathcal K$ on my 4,897 family-A representatives (`count_omega5.py` for the distributions): $\omega_5\in[\frac{135}{64},\frac{79}{32}]=[2.1094,2.4688]$; level 4745.3226: $\omega_5\in[\frac{17}8,\frac{39}{16}]$, exactly 58 orbits with $\omega_5=\frac{17}8$; best $\mathcal K_6=\frac{14225}3=4741.6667$, $\mathcal K_7=4740.7743$, $\mathcal K_{10}=4740.4854$, limit $4740.4808$, all attained at these 58 orbits (one of them: `04040516464616101010101010101021212121212121212020202020202020`, the author's representative); level 4743.6290: best $\mathcal K_6=4740.0000$; level 4742.7823: $4739.0054$. All equal to the author's table.

## Not checked

Section 6 beyond the top three levels (the evaluation of all 6,105,121 representatives; the annealing), Section 7 (requirements of a $d=6$ search, blind completions) and Section 8. The statement "these are the maxima over all partitions" is labelled a conjecture by the author and is one: the end point $0.352715$ is what the method reaches **if** no partition outside the known families has a larger $\mathcal K$.
