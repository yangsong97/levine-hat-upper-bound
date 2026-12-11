# Independent check of `reductions/split-bound.md` (weighted split bound) and of rule G14 of engine v5

Verifier 2. Labels: **[proven]** = I re-derived the proof myself; **[computed]** = exact integer / rational arithmetic with my own code (no floating point in any decision); **[estimate]** = not exact.

**Versions checked.** `reductions/split-bound.md`, 37,388 bytes, md5 `13d6eda5ffb09ff12c9e0aa0ec7978bd` (header line "Version 3", with Section 7a "pair caps"; the orchestrator refers to it as v5). `reductions/split-bound-vectors.txt` (60 nodes). `solvers/solvers-code-v5.zip`, sha256 `dcebfe28…106c`: README Section 9 (rule G14) and the functions `splitEll`, `splitEval`, `splitClasses`, `splitCut`, the call in `solve`, `penThresh` of `src/d5glue.cpp`.

## 0. Verdict

| Statement | Verdict | Basis |
|---|---|---|
| Section 1: conventions, formulas (N) for $H_5$, $h_w$, law of the keep pattern $z$ | **verified** | proven |
| Lemma 0 (identity (1)) | **verified** | proven; computed for every kept set of 720 cases |
| Theorem S | **verified** | proven; computed: 0 violations in 159,570 cases on 270 complete partitions |
| Theorem S$'$ (inequality (2), the two cases, the complement symmetry, comparison with S) | **verified** | proven; inequality (2) computed for 63,936 kept sets; 0 violations in 159,570 cases; equality occurs, so the bound is sharp |
| Corollary 1 (caps) | **verified** | proven (monotone in the caps; coefficients $\lambda_w\ge0$) |
| Admissible $\ell_w(z)$: $\varphi(\lvert D(z)\cap T_w\rvert)$; views of fully placed subspaces (frames); exact $\mathrm{osc}_w$ of a complete hyperplane; maxima of these | **verified** | proven; table $\varphi$ recomputed from scratch; (L) computed for every kept set and hyperplane of 720 cases, for $\varphi$ and for the frame bound |
| Special cases (a) uniform weights = L5 with caps, (b) weights on the incomplete hyperplanes = L3 | **verified** | proven; computed as identities |
| Corollary 2 ($K$-form) and "no double counting" | **verified** | proven |
| Section 4: complete / full hyperplanes, classes, Proposition 3, 255 designs at a pair root | **verified** | proven; computed by brute force (levels 3 to 6; all 465 pairs of hyperplanes at level 5) |
| Section 4: integer form (both displays, the halving by $z\mapsto\bar z$, monotone partial sums) | **verified** | proven; my integer implementation reproduces all 60 test vectors exactly |
| Rule G14 as stated in README Section 9 of engine v5 (integer inequality for $X$, prune rule, caps, $\ell_t$ with frames, early exit) | **verified: statement used = statement proven** | derivation re-done; the six functions read; the engine's G14 routine agrees with my code on 489,600 node/design cases |
| Section 7a: Proposition 5 (pair caps), full-hyperplane rule | **verified** (proof only; rests on properties of the engine's candidate placement and non-member caps that I did not check; no numerics) | proven |

No error and no gap found in Sections 1 to 4. Hypotheses that the theorems leave to the engine are listed in Section 7.

## 1. Sections 1 and 2 [proven]

- $c_U(x)=\frac12|U|+\frac12\hat f_U(x)$ (label $(a,1)$ covers $x$ iff $a\cdot x=0$ and contributes $+\chi_a$; $(a,0)$ contributes $-\chi_a$), $\mathbb E|U|=31$, hence $H_5=\frac14+\frac1{124}\mathbb E\max\hat f_U$; one level down $13440H_4=3360+224\,\mathbb E\max g$. (N) is correct. $\mathrm{osc}_w(U)$ is an integer (parity).
- The keep pattern $z$ of the $k$ node blocks is uniform for every completion (the $k$ blocks of $P$ that contain them are distinct), and $f_U(a)=f_z(a)$ for placed $a$.
- **Lemma 0.** $\sum_w\lambda_wg_w(x)=\sum_a(\sum_{w\ni a}\lambda_w)f_U(a)\chi_a(x)$; the coefficient is 1 on free $a$ by (C) and $1-\rho_a$ on placed $a$. Correct. $\rho_a$ may have any sign; nothing later needs $\rho\ge0$.
- **Theorem S.** Maximum of a sum $\le$ sum of maxima with $\lambda_w\ge0$; $\max_xR_z$ depends on $U$ through $z$ only. Correct.
- **Theorem S$'$.** Claim (2): for non-constant $\hat f_U$ take a maximiser $x_+$, a minimiser $x_-$, $t_0=x_++x_-$. By (1) the range of $\hat f_U$ is $\sum_w\lambda_w(g_w(x_+)-g_w(x_-))+R_z(x_+)-R_z(x_++t_0)$; the term $w=t_0$ vanishes because $g_{t_0}$ is $t_0$-periodic, every other term is $\le\lambda_wr_w$, the last is $\le D_{t_0}(R_z)$. If $t_0\notin\mathcal S$ nothing is subtracted ($\lambda_{t_0}=0$). For constant $\hat f_U$ the right side is $\ge0$ for any $t$. Then $-\lambda_tr_t\le-2\lambda_t\ell_t(z)$ by (L), expectation, and $\mathbb E(\max-\min)=2\mathbb E\max$ for $\hat f_U$ and $g_w$ by $U\mapsto U^c$ (measure preserving, $f_{U^c}=-f_U$). $M(z)$ depends on $U$ through $z$ only because $\ell$ is a function of the node and $z$. Correct. "At most S if $\ell\ge0$": $M(z)\le\max_tD_t(R_z)\le\max R_z-\min R_z$ and $R_{\bar z}=-R_z$. Correct.
- **Corollary 1.** $\mathbb E\max g_w=(h_w(P)-3360)/224\le(\mathrm{cap}_w-3360)/224$, coefficients $\lambda_w\ge0$. Correct. It needs $h_w(P)\le\mathrm{cap}_w$ only for $w\in\mathcal S$.
- **Admissible $\ell$.** $\mathrm{osc}_w(U)\ge\mathrm{mosc}(D(U)\cap T_w)\ge\varphi(|D(U)\cap T_w|)\ge\varphi(|D(z)\cap T_w|)$: the first by definition of mosc, the second by definition of $\varphi$ (smallest mosc over all sets of at least that size), the third because $D(U)\cap T_w\supseteq D(z)\cap T_w$ and $\varphi$ is non-decreasing. The view of a subspace of $T_w$ is an average of translates of $g_w$, so its oscillation is at most $\mathrm{osc}_w(U)$; if all its directions are placed it is a function of $z$. All choices are invariant under $z\mapsto\bar z$. Correct. [computed] `mosc.cpp`: all $2^{15}$ subsets of the 15 directions of a hyperplane with all sign patterns ($3^{15}$ cases): smallest mosc by size $0,1,2,2,2,3,4,4,4,4,4,4,4,5,5,4$, hence $\varphi=0,1,2,2,2,3,4,4,\dots,4$, as used.
- **Special cases.** (a) $\lambda\equiv\frac1{15}$: $\rho=0$, $R=0$, $M(z)=-\frac2{15}\min_w\ell_w(z)$, and $\frac{13440}{124\cdot15\cdot224}=\frac1{31}$, $\frac{13440}{124\cdot15}=\frac{224}{31}$: the bound is $\frac1{31}\sum_w\mathrm{cap}_w-\frac{224}{31}\mathbb E_z\min_w\ell_w(z)$. (b) $\lambda=\frac1{15}$ on the incomplete hyperplanes: (C) holds since every hyperplane through a free direction is incomplete, and $R_z=\frac1{15}\sum_{w\text{ complete}}g_w$. Both correct; (a) also checked as an exact identity in 810 computed cases.

## 2. Section 3 [proven]

Corollary 2: $K(P)=13440H_5(P)-\kappa\omega_5(P)\le B_{\rm ref}-\kappa\,\mathrm{OscLB}$ from Corollary 1 and $\omega_5(P)\ge\mathrm{OscLB}$, $\kappa\ge0$. The "no double counting" paragraph is right: the numbers $\ell_w(z)$ enter an upper bound of $H_5$ alone, pattern by pattern; $\mathrm{OscLB}$ enters through the definition of $K$; the two uses are independent. The consistency check (uniform weights and $\mathrm{OscLB}=\mathbb E_z\min_w\ell_w(z)$ give the sum test with $\Gamma$) is correct: $\frac{224}{31}+\kappa=\frac\Gamma{31}$.

## 3. Section 4 [proven]

- With $r$ independent placed hyperplanes the free directions are $a_0+V$, $V=W^\perp$. For $w\ne0$: $a_0+s\in T_w$ iff $w\cdot s=w\cdot a_0$. So $w\in W$ with $w\cdot a_0=1$: complete ($2^{r-1}$); $w\in W\setminus0$ with $w\cdot a_0=0$: full ($2^{r-1}-1$); $w\notin W$: classes $w+W$ of size $2^r$, $2^{5-r}-1$ classes. Correct.
- **Proposition 3.** For $u\in W$, $a_0+s\in T_{w+u}$ iff $u\cdot a_0=w\cdot s+w\cdot a_0$, true for exactly $2^{r-1}$ elements $u$ ($u\mapsto u\cdot a_0$ is a non-zero functional on $W$). So each class covers each free direction $2^{r-1}$ times, $c=2^{r-1}j+q$, and $\lambda=\frac1c$ on $\mathcal S$ satisfies (C). At a pair root: $c=2j+q$, $2^7\cdot2-1=255$ designs. Correct.
- **Integer form.** $W_z=cR_z$ has integer coefficients $c-n_{\mathcal S}(a)$. S and S$'$ times $c$; $cM(z)=\max_t[D_t(W_z)-2\cdot\mathbf 1[t\in\mathcal S]\ell_t(z)]$. In the solvers' units ($\Phi_5=2\mathbb E\max\hat f$, $\widetilde W_\varepsilon=2W_z$): $2^{k+1}c\,\Phi_5\le2^{k+1}\sum_{\mathcal S}\Phi_4^{\rm cap}(w)+\sum_\varepsilon\max_t[D_t(\widetilde W_\varepsilon)-4\cdot\mathbf 1[t\in\mathcal S]\ell_t(\varepsilon)]$. Re-derived; correct. $W_{\bar z}=-W_z$, $D_t(-W)=D_t(W)$, $\ell_t(\bar z)=\ell_t(z)$: the sum may be taken over half of the patterns and doubled. Every bracket maximum is $\ge0$ because a design contains no complete hyperplane and $D_t\ge0$ for $t\notin\mathcal S$; so partial sums are non-decreasing and an early exit "partial sum already too large $\Rightarrow$ this design does not cut" is safe.

## 4. Rule G14 of engine v5: statement used = statement proven

**README Section 9.** With $\mathrm{coef}(a)=c-n_{\mathcal S}(a)$, $Wt_\varepsilon=\sum_{\text{placed labels}}\mathrm{coef}(a)\varepsilon_{\rm block}\chi_{\rm label}=2W_z$ and $h=448\,N4/2^{30}$:
$$c\,2^{m+29}\Phi_5(P)\le X:=2^{m+1}\sum_{w\in\mathcal S}(N4^{\rm cap}_w-15\cdot2^{29})+2^{28}\sum_\varepsilon\max_{t\ne0}\big[D_t(Wt_\varepsilon)-4[t\in\mathcal S]\ell_t(\varepsilon)\big].$$
Re-derived from Theorem S$'$ and Corollary 1: $(\mathrm{cap}_w-3360)/224=(N4^{\rm cap}_w-15\cdot2^{29})/2^{29}$, so $c\,\Phi_5=2c\,\mathbb E\max\hat f\le\sum_{\mathcal S}(N4^{\rm cap}_w-15\cdot2^{29})/2^{28}+2^{-(m+1)}\sum_\varepsilon\max_t[\ldots]$; multiply by $2^{m+29}$. It is the last display of Section 4 times $2^{28}$. Correct.
**Prune rule.** $K(P)>\tau$ and $\omega_5(P)\ge\mathrm{OscLB}$ give $\Phi_5(P)>\frac{31(\tau-3360)+(\Gamma-224)\mathrm{OscLB}}{1680}=\frac AB$ (from $13440H_5=3360+\frac{1680}{31}\Phi_5$, $31\kappa=\Gamma-224$). So $XB\le Ac\,2^{m+29}$ excludes every such completion: this is Corollary 2, with the non-strict comparison on the right side. Correct. `penThresh` computes exactly this $A/B$ from $\tau=TP/TQ$, $\Gamma=GAMN/GAMD$, $\mathrm{OscLB}=oscW/(16\cdot2^{oscM})$.
**$\ell_t$ (`splitEll`).** $\max$ of $\varphi(|D(\varepsilon)\cap T_t|)$, the oscillation of the views of the frames $T_t\cap T_c$ of the complete hyperplanes $T_c$ (all their directions are placed), and the exact oscillation of a complete $T_t$: all admissible (Section 1 above). In the code: $V=T+T\circ\tau_c$ is 4 times the view of $T_c$, $V+V\circ\tau_{t_2}$ is 8 times the view of the frame $T_c\cap T_{t_2}=T_c\cap T_{t_2+c}$, whose range is $16\,\mathrm{osc}$; the bound is assigned to both $t_2$ and $t_2+c$; integrality is asserted. Consistent.
**`splitEval`.** Covering number counted for every free direction, abort unless constant and $\ge1$; abort on a complete member of $\mathcal S$ or a half-placed direction; `capTerm` $=2^{m+1}\sum(N4^{\rm cap}-15\cdot2^{29})$; $Wt$ built from the block vectors with coefficient $c-n(a)$; Gray sweep over the $2^{m-1}$ sign classes; per class the maximum over all 31 $t$ of $D_t(Wt)-[t\in\mathcal S]\,4\ell_t$; $X=$ `capTerm` $+2^{29}\cdot$half sum; cut iff $X\cdot B\le A\,c\,2^{m+29}$ in 128-bit integers. Early returns only ever return "not cut". 16-bit lanes cannot overflow ($|Wt|\le46\cdot29$). Consistent with the statement.
**Call (`solve`, `splitCut`).** Applied only when exactly $T_{16}$ and one $T_{w_1}$ are complete and 46 labels are placed, i.e. the placed set is $T_{16}\cup T_{w_1}$; caps are the array of the sum test of the same loop pass; OscLB is the node's current value; designs: all 255 unions of the 7 classes and $T_{16+w_1}$. Consistent with README.

**[computed] Cross-check of the engine's G14 routine with my code** (`split_engine_xcheck.py`; engine built from the v5 source on my machine). (1) The engine's option `splitvec` on the 60 vectors: "60 nodes, 180 designs compared, 0 mismatches; best design: 0 differences". (2) Option `splitcheck` on the 32 partitions of `data/plant_d5.txt`: for each partition, all 30 second hyperplanes, all 255 designs, without and with the frame terms (15,300 cases per partition, 489,600 in total), the engine reports the number of cases with equality "bound = $\Phi_5$" and the smallest slack. I recomputed both numbers with my own code (`split.cpp` for the integer sums including the frame terms, `ev.cpp` for the true values): identical equality counts for all 32 partitions (54 equalities in total) and identical smallest slack (compared to 6 decimals with the engine's printed value; mine is exact, e.g. $\frac{765}{248}$, $\frac{175}{62}$, 0). So the engine's $X$ agrees with an independent implementation of Theorem S$'$ with caps, with and without frames.

## 5. Numerical tests of the theorems [computed]

Code: `verification2/split-bound-check-code.zip`. All mine; `split_ref.py` is a slow reference written from the definitions, `split.cpp` computes the integer sums ($\sum_z\max_xqR_z$, $\sum_z\max_t[D_t(qR_z)-2p_t\ell_t(z)]$ for $\ell=\varphi$, $\ell=0$, $\ell=$ $\varphi$ with frames) for arbitrary integer weights $\lambda_w=p_w/q$ and arbitrary sets of free directions; true values $H_5(P)$, $h_w(P)$, $\omega_5(P)$ from `ev.cpp` (the evaluator checked in `d6-light-check.md`).

**R. Reference test, pointwise** (`split_test_ref.py`): 720 cases (60 complete partitions of level 5 with up to 8 blocks; nodes: pair root, three hyperplanes, one hyperplane, arbitrary free set of 1 to 14 directions; weights: designs, uniform, random rational solutions of (C)), 63,936 kept sets. For every kept set: Lemma 0 as an exact identity; inequality (2) with the exact ranges $r_t$; (L) for $\varphi$ and for the frame bound, for every hyperplane; $R_z$, $D_t(R_z)$ and the frame bound depend on $z$ only; every pattern $z$ occurs equally often. Then Theorems S and S$'$ with $\ell$ = the sharpest admissible choice (the exact minimum of $\mathrm{osc}_w(U)$ over the kept sets of a pattern), $\varphi$ with frames, $\varphi$, and 0: $\mathbb E\max\hat f\le S'_{\rm exact}\le S'_{\varphi+\rm frames}\le S'_\varphi\le S'_0\le S$ in all 720 cases; equality in S$'$ with the exact $\ell$ in 7 cases. The integer sums of `split.cpp` equal those of the reference in all 720 cases.

**B. Bulk test with true caps** (`split_tests.py`): 270 complete pair-free partitions (30 optima of `affine_d5.json`; 60 family-A representatives; 80 random with 3 to 9 blocks; 60 perturbations of optima; 40 hyperplane restrictions of $d=6$ optima); per partition two pair-root nodes with all 255 designs, one three-hyperplane node with all 63 designs, and nodes with one hyperplane or an arbitrary free set (1 to 16 directions) with uniform weights, weights on the incomplete hyperplanes only, and random rational weights with (C).

| family | partitions | cases | violations | equality in S$'$ ($\varphi$ / $\varphi$ + frames) |
|---|---|---|---|---|
| optima of `affine_d5.json` | 30 | 17,730 | 0 | 6 / 6 |
| family-A representatives | 60 | 35,460 | 0 | 23 / 35 |
| random, 3 to 9 blocks | 80 | 47,280 | 0 | 0 / 0 |
| perturbations of optima | 60 | 35,460 | 0 | 0 / 2 |
| restrictions of $d=6$ optima | 40 | 23,640 | 0 | 6 / 6 |
| **total** | **270** | **159,570** | **0** | |

Checked in every case: $13440H_5(P)\le B_{\rm ref}(\varphi+\text{frames})\le B_{\rm ref}(\varphi)\le B_{\rm ref}(\ell=0)\le B_{\rm plain}$; $\mathrm{OscLB}_\varphi:=\mathbb E_z\min_w\varphi(|D(z)\cap T_w|)\le\omega_5(P)$; $K(P)\le B_{\rm ref}-\frac{141}{62}\mathrm{OscLB}_\varphi$. Of the cases, 137,700 are pair-root designs, 17,010 three-hyperplane designs, 4,860 other weights or nodes.

**V. Test vectors** (`split_vectors.py`): all 60 nodes of `reductions/split-bound-vectors.txt`; for the three listed designs (all, greedy, best) $c$, $B_{\rm plain}$, $B_{\rm ref}$, $K_{589/2}$ and the flag "cut at 4742" agree as exact rationals in all 180 cases; for every node I evaluated all 255 designs (15,300 evaluations) and the best design (smallest $B_{\rm ref}$, ties by $c$ and by $\mathcal S$) is the listed one on all 60 nodes. Statistics of Section 7 reproduced: best design has $c=9$ on 36 nodes, $c=1$ on 17, $c=13$ on 7; the $K$-form cuts 18 nodes at $\tau=4742$ with the greedy design and 34 with the best design. (With the frame terms of G14 the best design cuts 42 of the 60; the frame terms lower the best design on 49 nodes.)

**P. Proposition 3** (`split_tests.py`): 2,800 random independent families at levels 3 to 6 (all $r$): numbers of complete and full hyperplanes, number and size of classes, covering number $2^{r-1}$: no violation. Level 5, all 465 pairs of hyperplanes: 7 classes of 4, one full hyperplane, 255 designs, $c=2j+q$.

## 6. Section 7a [proven, no numerics]

- At a pair root, for a free direction $a$: $a\cdot u=0$ ($u=16+w_1$), so $T_w$ and $T_{w+u}$ contain the same four free directions; the 28 generic hyperplanes form 14 pairs and each class consists of two pairs. Correct.
- **Proposition 5.** If $P|_{T_w}$ is a list member it is one of the candidates with the block identification induced by $P$; this places the 8 free labels of $T_w$, which are the 8 free labels of $T_{w+u}$, and the child's partition of the placed labels is the restriction of $P$, so the value computed for the now complete $T_{w+u}$ is $h_{w+u}(P)$; (ii) is symmetric; otherwise both values are at most the non-member caps. Correct, given that the candidate placement is complete and the non-member caps are valid (properties of the engine, not checked here). A class contains both members of a pair with equal weight, so the replacement of $\mathrm{cap}_w+\mathrm{cap}_{w+u}$ by $PC(w)$ is legitimate in the sum test and in a design.
- **Full-hyperplane rule.** $\partial B_{\rm ref}/\partial\mathrm{cap}_w=\frac{13440}{124\cdot224\,c}=\frac{15}{31c}$, hence $h_w(P)>\mathrm{cap}_w-\frac{31c}{15}(B_{\rm ref}-\kappa\mathrm{OscLB}-\tau)$ for a completion with $K(P)>\tau$. Correct.

## 7. What the theorems leave to the engine (not checked here)

1. **Caps.** Corollary 1 needs $h_w(P)\le\mathrm{cap}_w$ for every $w\in\mathcal S$ and every completion the subtree is responsible for (completions with $K>\tau$ within the clamps). This is the validity of the engine's `cap[]` (G4/G8, clamps, list floor), the same hypothesis as for its sum test.
2. **OscLB.** Corollary 2 needs $\omega_5(P)\ge\mathrm{OscLB}$ for the same completions (the engine's L6(c) sweep and inheritance).
3. **$\varphi$** is the minorant of mosc; I recomputed the table. The engine's table `OSCTAB` must be this `PHI` (it is, by default; the option `ceilsqrt` selects a weaker valid one).
4. Everything in `d5glue.cpp` outside the six functions named above, in particular list mode, G12, G13 and the order of the node tests, belongs to the code check of the structure agent.

Not checked: Sections 5 to 8 of `split-bound.md` (the author's tests and all measurements), the LP weights, the greedy chain (I reproduced the listed greedy values, not the choice of the greedy design).

## 8. Minor remarks

1. Section 5 of `split-bound.md` tests "255 resp. 15" designs at nodes with two resp. three hyperplanes. By Section 4 a three-hyperplane node has 3 classes and 3 full hyperplanes, i.e. $2^6-1=63$ designs; I tested all 63.
2. The header of the document says "Version 3"; the file on the folder is the one with Section 7a.
3. Theorem S$'$ is sharp: equality $13440H_5(P)=B_{\rm ref}$ occurs with the true caps (54 of the 489,600 cases of test (2) in Section 4; 35 resp. 49 of the 159,570 cases of test B), so no slack is hidden in the constants.

## 9. Files

`verification2/split-bound-check-code.zip`: `split.cpp`, `mosc.cpp`, `split_lib.py`, `split_ref.py`, `split_test_ref.py`, `split_tests.py`, `split_vectors.py`, `split_engine_xcheck.py`, their logs, and copies of `ev.cpp`, `lib.py`, `ref.py`. `split_ref.py` needs numpy (integer arrays only). Run times on 4 cores: reference test 45 s, bulk test 40 s, vectors 4 s, engine cross-check 45 s.
