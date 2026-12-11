# Independent check of `reductions/d6-light.md` ("d=6 light")

Verifier 2. Labels: **[proven]** = I re-derived the proof myself; **[computed]** = exact integer / rational arithmetic with my own code (no floating point in any decision, no code shared with other agents); **[estimate]** = not exact.

**Version checked:** v4 of `reductions/d6-light.md` (32,900 bytes, md5 `96060add90e1d02d826aa6477dc448da`): Sections 1 to 4 line by line, Section 6a as a separate item. History: I read v1/v2 first and reported three findings; the author fixed them in v3; v4 = v3 plus Section 6a. All statements below refer to v4.

## 0. Verdict

| Statement | Verdict | Basis |
|---|---|---|
| Constants of Section 1 ($13440\beta_6=\frac{160}{93}$, $\kappa_5=\frac{141}{62}$, $\kappa_6=\frac{103}{186}$, range of $\Gamma$, $D\ge10$) | **verified** | proven by hand; recomputed exactly |
| Lemma 1(a): $13440\max H_D\le\max_PK_6(P)$ over pair-free level-6 $P$, $D\ge10$ | **verified** | proven; hypotheses of Corollary 3 of `d6-feasibility.md` checked one by one |
| Lemma 1(b): $K_6(P)\le\widetilde K_6(P)\le\frac1{63}\sum_TK_5(P|_T)$ | **verified** | proven; computed: 0 violations on 68,106 pair-free level-6 partitions (4,746 in the main test, 63,360 in an adversarial search) |
| Proposition 2 (a), (b), (c) | **verified** | proven; (b) also computed exhaustively (every set of normals with $F\neq\varnothing$ in $\mathbb F_2^6$) |
| Theorem 3 | **verified** (v1/v2 proof had a gap for $M\le f$; the v3 fix is correct and complete) | proven |
| Section 3 (statement CERT$_f$, group $G_5$, supersets, representatives) | **verified** as the correct and sufficient requirement on the list; that the $d=5$ engine actually proves CERT$_f$ was **not checked** | proven (the requirement); computed ($|G_5|$, invariance on samples) |
| Section 4 search specification and Proposition 4 | **verified with correction**: v1/v2 had a real error in the definition of cap$(T)$ in test 2; the v3 definition is correct, and the other places re-read by the author (test 1, test 3, branching (i), child (ii), leaf (ii), proof of Proposition 4) are correct and consistent | proven; a toy version of the whole search (level 3 from level-2 lists) against brute force lost no partition |
| Section 6a "What is valid" and the frame criterion | **verified with one remark** (Proposition 2 holds under CERT$'$ only with the hypothesis $K_6(P)>\tau$, not "average $>\tau$"; this is how Theorem 3 and Proposition 4 use it) | proven; no numerics |
| [computed] items inside Sections 1 to 3 (values on $P_6$, table of Section 3, list sizes from the family-A table) | **reproduced** | computed |

No gap remains in Sections 1 to 4. The chain "list with CERT$_f$ $\Rightarrow$ search of Section 4 reports nothing $\Rightarrow$ $V_2\le\tau/13440$" is sound **provided** (i) the cited results of `d6-feasibility.md` hold (I re-derived them while reading, see Section 8), (ii) the list really satisfies CERT$_f$, (iii) the gluing engine implements Section 4. Items (ii) and (iii) are outside the document and were not checked (Section 9).

## 1. Constants [proven, computed]

- $\beta_d=\frac1{2(2^d-1)(2^d-2)}$: $13440\beta_6=\frac{13440}{2\cdot63\cdot62}=\frac{160}{93}$; $13440\beta_5=\frac{224}{31}$; $13440\beta_j=\frac{160}{381},\frac{224}{2159},\frac{32}{1241},\frac{160}{24893}$ for $j=7..10$.
- $\kappa_5=\frac{\Gamma-224}{31}=\frac{141}{62}$ for $\Gamma=\frac{589}2$; $\kappa_6=\kappa_5-\frac{160}{93}=\frac{423-320}{186}=\frac{103}{186}=\frac{\Gamma-832/3}{31}$. So $\kappa_6\ge0$ iff $\Gamma\ge\Gamma_6=\frac{832}3$ (the lower limit added in v3 is right).
- $\Gamma_D=224+31\cdot13440(\beta_6+\dots+\beta_D)$: $\Gamma_{10}=\frac{1532050112}{5201031}=294.5666\ldots>\frac{589}2>\Gamma_9=294.3673\ldots$. So $\Gamma=\frac{589}2$ is valid exactly for $D\ge10$. Equivalent form used in Lemma 1(a): $13440(\beta_7+\dots+\beta_{10})=0.555912\ldots\ge\kappa_6=0.553763\ldots$ (checked as exact fractions for $D=6..12$).
- $|GL(5,2)|=31\cdot30\cdot28\cdot24\cdot16=9{,}999{,}360$; the maps $(a,b)\mapsto(a,b+a\cdot x_0+e)$ are 64 distinct maps normalised by the linear ones, so $|G_5|=64\cdot9{,}999{,}360=639{,}959{,}040$.
- $\tau=\frac{8M+55f}{63}=f+\frac8{63}(M-f)$; "members forced" $n\ge33,17,9,5,3$ for $k=0,1,2,4,8$ ($n>16/k$, resp. $n>32$); coefficients $\frac{32}{63},\frac{16}{63},\frac8{63},\frac4{63},\frac2{63}=0.508,0.254,0.127,0.063,0.032$.
- $M^*=\frac{147105}{31}-\frac{141}{62}\cdot\frac{17}8=\frac{2351283}{496}$ (the conjectured maximum of $K_5$). All 12 rows of the table of Section 3 ($\tau$ and $\tau/13440$ for $M=M^*$) agree to the printed precision.

## 2. Section 1: Lemma 1 [proven]

**(a)** Corollary 3 of `d6-feasibility.md` is applied with $e=6$, $c=\kappa_6/13440$ and $D\ge10$. Its hypotheses: $e\ge2$; $D>e$; $0\le c\le c_{6,D}=\beta_7+\dots+\beta_D$. All hold by Section 1 above ($c_{6,D}$ increases with $D$). Its conclusion is a maximum over **pair-free** level-6 partitions, as Lemma 1(a) states. The two pair-freeness facts used inside Corollary 3:
- $\max H_D$ is attained on a pair-free partition. I re-derived this: if a block contains $(a,0)$ and $(a,1)$, make these two labels singletons. Conditionally on all other blocks (count function $g$), the old contribution is $\max g+\frac12$ on average over the block's coin, the new one is $\frac14[\max g+(\max g+1)+\max_x(g+\mathbf 1_{a\cdot x=1})+\max_x(g+\mathbf 1_{a\cdot x=0})]\ge\max g+\frac12$, because at a maximiser of $g$ one of the two indicators is 1. So $H$ does not decrease.
- A restriction of a pair-free partition is pair-free (its blocks are subsets of blocks).

**(b)** (F2) at $d=6$ gives $13440H_6\le\frac1{63}\sum_T13440H_5(P|_T)-\frac{160}{93}\omega_6$; subtracting $\kappa_6\omega_6$ gives $K_6\le\widetilde K_6$ since $\frac{160}{93}+\kappa_6=\kappa_5$. Theorem 1 at $d=6$ ($\omega_6(P)\ge\omega_5(P|_T)$ for each of the 63 $T$) and $\kappa_5\ge0$ give $\widetilde K_6\le\frac1{63}\sum_TK_5(P|_T)$. Both cited results hold for every partition (not only pair-free ones) and for $d=6$ ((F2) needs $d\ge2$, Theorem 1 needs $d\ge3$). Correct.

The restriction $P|_T$ is used as a level-5 object through "any linear isomorphism" $T\cup\{0\}\cong\mathbb F_2^5$; $H_5$, $\omega_5$ do not depend on the choice (two choices differ by an element of $GL(5,2)$). I tested this numerically as well (Section 7, test A).

## 3. Section 2: Proposition 2 and Theorem 3 [proven]

**Hypothesis (H).** $\mathcal L\supseteq\{K_5>f\}$ and $M\ge K_5(Q)$ for **all** pair-free $Q$. This is the right form: $M$ is a global bound, not merely the maximum of a list. With $\mathcal L=\{K_5>f\}\neq\varnothing$ the maximum of the list is the global maximum, and with a superset $M=\max(f,\max_{\mathcal R_f}K_5)$ is a global bound (every $Q$ with $K_5>f$ is equivalent to an output element by CERT$_f$, all others are $\le f$). No misuse of $M$ found.

**Proposition 2.** $P$ must be pair-free (it is: "for a pair-free $P$ of level 6" before the statement), so that every $P|_T$ is a pair-free level-5 partition and (H) applies to it.
- (a) $63\tau<\sum_TK_5(P|_T)\le nM+(63-n)f$, hence $n(M-f)>63(\tau-f)>0$. Correct; it uses only "non-member $\Rightarrow K_5\le f$" and "member $\Rightarrow K_5\le M$". The inequality is strict, so $n\ge\lfloor63\frac{\tau-f}{M-f}\rfloor+1$.
- (b) $F=\{a\ne0:a\cdot w=1\ \forall w\in\mathcal M\}$ is exactly the set of directions in no member hyperplane ($a\in T_w$ iff $a\cdot w=0$; for $n\ge1$ the condition excludes $a=0$ by itself). If $a_0\in F$ then $F=a_0+\mathcal M^\perp$, $|F|=2^{6-r}$; $w\mapsto a_0\cdot w$ is a linear functional on $\langle\mathcal M\rangle$ equal to 1 on $\mathcal M$, so $\mathcal M$ lies in an affine hyperplane of $\langle\mathcal M\rangle$: $n\le2^{r-1}=32/|F|$. Correct.
- (c) $|F|\le32/n<\frac{32(M-f)}{63(\tau-f)}\le2k$ when $\tau-f\ge\frac{16}{63k}(M-f)$; $|F|$ and $k$ are powers of 2, so $|F|\le k$. For $k=0$: $|F|<1$. Correct.
- The parenthesis after the proof ($n\ge5,9,17,33$) and "three members on a line cover all 63 directions" are correct.

**Theorem 3.** v3/v4 proof: with $c=\frac{16}{63k}$ or $\frac{32}{63}$ ($0<c<1$). Case $M\le f$: $\tau\ge f+c(M-f)=M+(1-c)(f-M)\ge M$ and $K_6(P)\le\frac1{63}\sum_TK_5(P|_T)\le M\le\tau$. Case $M>f$: then $\tau>f$, Proposition 2 applies (its hypotheses are now $f<\tau$, $f<M$), and a $P$ with $K_6(P)>\tau$ lies in $\mathcal P_k(\mathcal L)$. Then Lemma 1(a). Correct and complete. (In v1/v2 the case $M\le f$ was not covered by the cited proposition; the theorem itself was true.)

The step from "average over hyperplanes exceeds $\tau$" to "enough members" has no gap: it is the pigeonhole inequality (a) and nothing else. The price is visible in the constants: the bound is $f+\frac{8}{63}(M-f)$ for $k=2$.

## 4. Section 3: what the list must satisfy [proven as a requirement]

- CERT$_f$ (every pair-free $Q$ of the 62 labels with $K_5(Q)>f$ is $G_5$-equivalent, up to renaming blocks, to an output element) is exactly what (H) needs once $\mathcal L$ is taken as the $G_5$-closure of the output. "Every pair-free $Q$" means: any number of blocks from 2 to 62.
- The three generator types preserve $H_5$ and $\omega_5$: a linear map and a translation permute the points ($(Aa)\cdot x=a\cdot A^{\mathsf T}x$; $(a,b+a\cdot x_0)$ covers $x$ iff $(a,b)$ covers $x+x_0$), linear maps permute the hyperplanes and translations fix each; the exchange replaces $g$ by $-g=g_{U^c}$, which preserves every $\mathrm{osc}_T(U)$ and, with the measure-preserving map $U\mapsto U^c$ and $\mathbb E|U|=\mathbb E|U^c|$, preserves $\mathbb E\max_xc_U$. [computed] on 90 level-5 partitions × 4 images and on 33 level-6 optima × 2 images: no mismatch.
- The stabiliser of $T_{32}$ in the level-6 group induces all of $G_5$ on $T_{32}$ (every linear map of $T_{32}$ and every linear functional on $T_{32}$ extend; the exchange restricts to the exchange). This is what Proposition 4 uses for the root normalisation.
- Supersets: correct for Proposition 2 and, with the v3 definition of cap, for the search. A non-pair-free output element is harmless: no restriction of a pair-free $P$ equals it, it can only raise caps and $M$.
- "Comparing two engines" and "duplicates and representatives": correct (nothing in Sections 2 and 4 depends on the choice of representative).

## 5. Section 4: the search and Proposition 4 [proven, with the v3 correction]

**Incidence facts** (preamble of Section 4, and "Candidate generation"): three hyperplanes of a line cover all 63 directions and share 15; two hyperplanes share 15 and leave 16 directions, all inside the third hyperplane of their line; $j$ independent normals leave $2^{6-j}$ directions and complete exactly the $2^{j-1}$ hyperplanes whose normal is an odd combination; a further independent hyperplane has $15,23,27$ directions placed for $j=1,2,3$. All proven by hand and [computed] by brute force (all 1,953 pairs; 3,000 random independent families; 20,000 random families of placed hyperplanes).

**Root normalisation.** For $P$ pair-free with $K_6(P)>\tau$: move a hyperplane with the largest $K_5$ to $T_{32}$, then use a lift of an element of $G_5$ to make $P|_{T_{32}}$ the chosen representative $Q_0$. By Lemma 1(b) $K_5(Q_0)\ge\frac1{63}\sum_TK_5\ge K_6(P)>\tau\ge f$, so $Q_0\in\mathcal L$ and it is a root. Correct. The tie paragraph of v2 to v4 is correct: comparisons with the root must be non-strict; the finer preorder (orbits ordered by $K_5$ descending, then index; reject only orbits strictly before the root's) is valid because the hyperplane with the largest $K_5$ is a member ($K_5>\tau\ge f$) and all non-members have $K_5\le f$; the warning against index rules inside the root's own orbit is right. The optional reduction by the stabiliser of the root is not specified in detail, so there is nothing to verify; any concrete rule needs its own proof.

**Branching.** If the node contains $P$ and branches on $T$: if $P|_T\in\mathcal L$, then $c=P|_T$ is an image of a list element, is consistent with the placed labels (same induced partition of the placed labels of $T$), has $K_5\le K_5(Q_0)$, and each block of $c$ without a placed label is the trace of a block of $P$ that is either a node block without a placed label in $T$ or contains no placed label at all (a new block); distinct blocks of $c$ come from distinct blocks of $P$ (injective). So exactly one child of type (i) contains $P$. If $P|_T\notin\mathcal L$, child (ii) contains $P$. Correct. In v3/v4 the candidates are **all** elements of $\mathcal L$ with $K_5\le K_5(Q_0)$, including elements with $K_5\le f$ of a superset: necessary, because "clamped" means $P|_T\notin\mathcal L$, not $K_5\le f$.

**Test 1** (v3/v4): discard if a completed hyperplane has $K_5>K_5(Q_0)$ (strictly) or is clamped with its restriction in $\mathcal L$. Never discards a node containing $P$ (normalisation; definition of "contains"). Correct, also for supersets.

**Test 2, the finding.** In v1/v2, cap$(T)$ for an incomplete unclamped $T$ was "the largest $K_5\le K_5(Q_0)$ of a consistent element". This was wrong in two cases: (1) when $\mathcal L$ is a strict superset and all consistent elements have $K_5<f$, a $P$ in the node may have $T$ as a non-member with $K_5(P|_T)$ between that value and $f$, and the node could be discarded although it contains $P$; (2) when consistent elements exist but none has $K_5\le K_5(Q_0)$ the cap was undefined. v3/v4: cap$(T)=f$ if clamped, otherwise $\max\{f,\max\{K_5(c):c\in\mathcal L\text{ consistent},K_5(c)\le K_5(Q_0)\}\}$ with $\max\varnothing=-\infty$. With this definition the three-case argument in the proof (complete: exact value; incomplete clamped: non-member, $\le f$; incomplete unclamped: non-member $\le f\le$ cap, or member and then one of the consistent elements) is correct.

**Test 3.** $63\tau<63K_6(P)\le\sum_T(13440H_5(P|_T)-\kappa_5\omega_6(P))$ and $\omega_6(P)\ge\max(\Omega,\omega_5(P|_T))$ (definition of $\Omega$; Theorem 1). Complete $T$: the term used is exactly the bound. Incomplete clamped: summand $\le K_5(P|_T)\le f$. Incomplete unclamped: $\le f$ for a non-member, $\le\max_c[\ldots]$ for a member; the maximum with $f$ is present. Correct. (The inner maximum runs over all consistent elements; restricting it to $K_5(c)\le K_5(Q_0)$ would also be valid.)

**Child (ii).** Clamping $T$ assumes only $P|_T\notin\mathcal L$; (H) then gives $K_5(P|_T)\le f$; the labels of $T$ stay free and $T$ is never branched on again. Correct.

**Leaves.** (i) exact $K_6$. (ii) every incomplete hyperplane clamped and free directions left: all caps are $f$; the free directions are placed in all pair-free ways, $m(m-1)+2m+1=m^2+m+1$ per direction; each completion is tested with $K_6$; test 1 on the completed hyperplanes is optional there, as v3/v4 say. Correct. Every branching step completes or clamps a hyperplane, so the path of $P$ ends in a leaf after at most 63 steps.

**"How early the search dies".** A node with all incomplete hyperplanes clamped and at least 4 free directions has placed normals of rank $r\le4$, hence at most $2^{r-1}\le8$ complete hyperplanes, each $\le K_5(Q_0)\le M$: sum $\le8M+55f\le63\tau$ when $\tau\ge f+\frac8{63}(M-f)$. Correct.

**Proposition 4** is therefore correct for every $f\le\tau$ and every $\mathcal L$ with (H). Note that it does not use Proposition 2 or Theorem 3: the bound $V_2\le\tau/13440$ follows from Proposition 4 and Lemma 1(a) alone; Proposition 2 only predicts for which $(f,\tau)$ the search is small.

## 6. Attempts to break it

1. *Average versus members.* Checked the strictness and direction of every inequality in Proposition 2; on 337,824 instances with toy lists (Section 7, test D) no violation.
2. *$M$: list maximum versus global maximum.* (H) demands a global bound and the text says how the list provides it. Correct. The value $M^*=\frac{2351283}{496}$ is a conjecture until a list run certifies it; nothing in the proofs uses the conjecture.
3. *Hidden assumptions on the list.* Found none beyond CERT$_f$: closure under $G_5$ and block renaming is by construction (closure of the output); representatives are arbitrary; completeness is needed for all pair-free partitions with any number of blocks; pair-freeness of restrictions is automatic.
4. *Search specification.* The error in cap$(T)$ (above). Beyond it I tried: ties at the root (handled by non-strict comparison); a clamped hyperplane that later completes (test 1, both variants of the list); a hyperplane that completes without ever being branched on (exact value is used; fine); a member whose blocks merge with existing blocks having labels only outside $T$ (covered by "node blocks without a label in $T$"); leaf (ii) with new blocks shared between the two labels of different free directions (covered: blocks are created one direction at a time and later directions may use them). No further problem found.
5. *Toy end-to-end test* [computed]: I implemented Section 4 literally one level pair lower (level 3 glued from lists of level-2 partitions; 7 hyperplanes instead of 63) and compared with a brute force over all 65,766,991 pair-free partitions of the 14 labels. See Section 7, test G: no partition lost in any run.

## 7. Numerical tests [computed]

All code is mine (`verification2/d6-light-check-code.zip`): `ref.py` (slow reference, straight from the definitions of `d6-feasibility.md` Section 1), `ev.cpp` (fast evaluator, integers), `lib.py` (Fractions). Decisions are made on integers and Fractions only.

**A. Evaluator cross-check** (`xcheck.py`). `ev.cpp` against `ref.py` on 187 partitions of levels 2 to 6 (pair-free and not): $H_d$ and $\omega_d$ identical in all cases. Restrictions: 690 (partition, hyperplane) pairs, each computed four ways (C++; reference with the standard basis of $T$; reference with a random basis; directly inside level $d$ without relabelling): identical.

**B. Reference values** (`test_lemma1.py`, Part B). $P_6$ = `designs/partitions/affine_recursive_d6.json` (9 blocks): $13440H_6=4725$, $\omega_6=\frac{81}{16}$, $K_6=\frac{4684419}{992}=4722.1966$, $\widetilde K_6=\frac{4685859}{992}=4723.6482$, $\frac1{63}\sum_T13440H_5=4735.1613$, $\frac1{63}\sum_TK_5=\frac{8210511}{1736}=4729.5570$; profile 48 hyperplanes at $\frac{147105}{31}$ with $\omega_5=\frac{39}{16}$, 12 at $\frac{146790}{31}$ with $\omega_5=\frac94$, 3 at $\frac{141750}{31}$ with $\omega_5=\frac{15}4$. All reference values of the assignment are reproduced exactly. The 32 partitions of `affine_d6.json`: all have $13440H_6=4725$, $\omega_6\in[\frac{35}8,\frac{157}{32}]$, $K_6\in[4722.28,4722.58]$, $\frac1{63}\sum_TK_5\in[4728.62,4729.42]$; the largest $K_5$ of a restriction is exactly $M^*=\frac{2351283}{496}$.

**C. Lemma 1(b)** (`test_lemma1.py`, Part C). For each partition: $K_6\le\widetilde K_6\le\frac1{63}\sum_TK_5$, (F2) at $d=6$, and Theorem 1 for each of the 63 hyperplanes.

| family (pair-free, level 6) | cases | violations | smallest $\widetilde K_6-K_6$ | smallest $\mathrm{avg}K_5-\widetilde K_6$ |
|---|---|---|---|---|
| random, at most $k$ blocks, $k=2..12$ | 3,360 | 0 | 1.7204 | 2.9601 |
| explicit optima ($P_6$ and `affine_d6.json`) | 33 | 0 | 1.2903 | 4.7763 |
| random $G_6$-images of the optima | 66 | 0 | 1.2903 | 4.7763 |
| perturbations of the optima (1, 2, 3, 4, 6, 8 labels moved) | 1,188 | 0 | 0.9677 | 4.4127 |
| perturbations of the optima (12 to 30 labels moved) | 99 | 0 | 6.0249 | 4.9983 |
| **total** | **4,746** (298,998 restrictions) | **0** | | |

The $G_6$-images also confirm the invariance of $H_6$, $\omega_6$ and of the multiset of $(H_5,\omega_5)$ over the 63 restrictions (66 images, 0 mismatches).

*Adversarial search* (`test_climb.py`): local search minimising each slack from 6 starting points (3 optima, 3 random), 63,360 partitions evaluated exactly: 0 violations. The slack of (F2) reaches exactly 0 (so $K_6\le\widetilde K_6$ is attained with equality on some partitions); the smallest $\mathrm{avg}K_5-\widetilde K_6$ found is $\frac{9353}{5208}=1.796$; the smallest total slack $\mathrm{avg}K_5-K_6$ is $\frac{564}{217}=2.599$.

**D. Proposition 2 with toy lists** (`test_lemma1.py`, Part D). For each of the 4,746 partitions, toy floors $f$ (up to 12 per partition, chosen among and between the 63 values $K_5(P|_T)$), list $\mathcal L_f=\{K_5>f\}$ (so members are the hyperplanes with $K_5(P|_T)>f$), two choices of $M$ (the sharpest one for this $P$, $\max_TK_5(P|_T)$, and $\max(\cdot,M^*)$), six values of $\tau$ in $(f,\mathrm{avg}_TK_5)$: 337,824 instances $(P,f,M,\tau)$. $F$ is computed from its definition (directions in no member hyperplane), $r$ by elimination. Violations of (a): 0; of (b): 0; of (c): 0; of the $k$-form of (c): 0 (premise true in 52,637 / 111,473 / 169,912 / 227,813 / 271,659 instances for $k=1,2,4,8,16$ and 14,767 for $k=0$). $F\neq\varnothing$ occurred in only 156 instances (as the proposition predicts, the average cannot exceed $\tau>f$ with few members), so (b) was tested separately:

**E. Proposition 2(b), exhaustive** (`linalg.cpp`). For every $a_0\ne0$ and every non-empty subset $\mathcal M$ of $\{w:a_0\cdot w=1\}$ (these are all sets with $F\neq\varnothing$): $|F|=2^{d-r}$ and $|\mathcal M|\le2^{r-1}$. Dimension 6: 270,582,939,585 sets $=63\cdot(2^{32}-1)$, 0 violations. Dimensions 2 to 5: 9; 105; 3,825; 2,031,585 sets, 0 violations.

**F. Family-A table** (`test_famA.py`). All representatives of `reductions/familyA-K5-table.zip` re-evaluated: 37,935 rows (37,935 distinct block strings), $H_5$, $\omega_5$, $K_5$, number of blocks identical to the file in every row, all pair-free; maximum $K_5=\frac{2351283}{496}$, attained by 58 rows with $(13440H_5,\omega_5)=(\frac{147105}{31},\frac{17}8)$. Rows with $K_5>f$: 1,161 ($f=4739.70$), 1,185 (4738.83), 4,605 (4738.00), 4,857 (4737.39), 6,843 (4737.00), 37,935 (4736.25): the counts of the table of Section 3. Not checked: completeness of these lists, pairwise inequivalence of the representatives.

**G. Toy end-to-end test of Section 4** (`brute3.cpp`, `toy_search.py`). Level 3 from level 2, with $K_3=13440H_3-40\,\omega_3$ and $K_2=13440H_2-200\,\omega_2$ ($13440\beta_3=160$, so the analogue of Lemma 1(b) holds by (F2) and Theorem 1 at $d=3$).
- Brute force: all 65,766,991 pair-free partitions of the 14 labels of level 3 (the count agrees with inclusion-exclusion over Bell numbers); maximum $13440H_3=4860$, attained by 3,920 partitions; 814,928 partitions with $13440H_3>4755$ kept with exact $H_3$, $\omega_3$. On all of them the analogue of Lemma 1(b) and Theorem 1 holds (0 violations).
- Level 2: all 87 pair-free partitions; $H_2$, $\omega_2$ invariant under all 48 elements of $G_2$ (4,176 pairs checked). $K_2$ takes the values 5040 (8 partitions), 4875 (45), 4710 (30), 4380 (4).
- Search: state, root, tests 1 and 2, branching (i)/(ii), leaves (i)/(ii) as in Section 4, with lists $\{K_2>f\}$, threshold supersets, and supersets that are not threshold sets. Roots: list elements with $K_2>\tau$ placed on $T_4$ without symmetry reduction, so the statement tested is: every pair-free $P$ with $K_3(P)>\tau$ for which $T_4$ has the largest $K_2$ and carries one of the roots used is reported. "Truth" is the brute-force set. Because the level-2 relaxation is loose (5040 against 4860) the trees are large; the runs use only the first 1, 2 or 3 roots of each value of $K_2$ (column "roots used"), with the truth restricted accordingly ("in scope").

| list (size) | $f$ | $\tau$ | cap rule | roots used | nodes | complete leaves | leaves (ii) (with 1/2/4 free directions; completions) | nodes cut by test 1 (clamp) | truth: $K_3>\tau$ / in scope | reported | lost | extra | Prop. 2 analogue violated |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $\{K_2>0\}$ (87) | 0 | 4849 | v3 | 6 | 2,329,202 | 1,940,362 | 0 (0/0/0; 0) | 0 | 1,344 / 288 | 288 | 0 | 0 | 0 |
| $\{K_2>4380\}$ (83) | 4380 | 4849 | v3 | 6 | 2,912,994 | 1,940,362 | 0 (0/0/0; 0) | 547,008 | 1,344 / 288 | 288 | 0 | 0 | 0 |
| $\{K_2>f\}$ plus the partitions with $K_2\in\{4380\}$ (57) | 4710 | 4849 | v2 | 2 | 2,046,664 | 580,386 | 1,408 (1408/0/0; 39,344) | 1,324,785 | 1,344 / 96 | 96 | 0 | 0 | 0 |
| $\{K_2>4710\}$ (53) | 4710 | 4849 | v3 | 2 | 2,143,098 | 648,910 | 1,552 (1552/0/0; 42,608) | 1,331,059 | 1,344 / 96 | 96 | 0 | 0 | 0 |
| $\{K_2>f\}$ plus the partitions with $K_2\in\{4380\}$ (57) | 4710 | 4849 | v3 | 2 | 2,152,346 | 649,102 | 1,552 (1552/0/0; 42,608) | 1,342,907 | 1,344 / 96 | 96 | 0 | 0 | 0 |
| $\{K_2>0\}$ (87) | 4380 | 4844 | v2 | 6 | 2,931,098 | 1,940,362 | 0 (0/0/0; 0) | 554,244 | 3,920 / 672 | 672 | 0 | 0 | 0 |
| $\{K_2>0\}$ (87) | 4380 | 4844 | v3 | 6 | 2,931,098 | 1,940,362 | 0 (0/0/0; 0) | 554,244 | 3,920 / 672 | 672 | 0 | 0 | 0 |
| $\{K_2>f\}$ plus the partitions with $K_2\in\{4380\}$ (57) | 4710 | 4844 | v2 | 2 | 2,046,664 | 580,386 | 1,408 (1408/0/0; 39,344) | 1,324,785 | 3,920 / 224 | 224 | 0 | 0 | 0 |
| $\{K_2>f\}$ plus the partitions with $K_2\in\{4380\}$ (57) | 4710 | 4844 | v3 | 2 | 2,152,346 | 649,102 | 1,552 (1552/0/0; 42,608) | 1,342,907 | 3,920 / 224 | 224 | 0 | 0 | 0 |
| $\{K_2>f\}$ plus the partitions with $K_2\in\{4380\}$ (57) | 4800 | 4844 | v2 | 2 | 3,521,170 | 580,386 | 12,268 (11334/934/0; 1,302,688) | 2,732,502 | 3,920 / 224 | 224 | 0 | 0 | 0 |
| $\{K_2>f\}$ plus the partitions with $K_2\in\{4380\}$ (57) | 4800 | 4844 | v3 | 2 | 3,774,088 | 649,102 | 12,946 (11956/990/0; 1,352,246) | 2,863,062 | 3,920 / 224 | 224 | 0 | 0 | 0 |
| $\{K_2>4800\}$ (53) | 4800 | 4844 | v3 | 2 | 3,760,484 | 648,910 | 12,946 (11956/990/0; 1,352,246) | 2,845,742 | 3,920 / 224 | 224 | 0 | 0 | 0 |
| $\{K_2>4840\}$ (53) | 4840 | 4844 | v3 | 2 | 5,559,546 | 648,910 | 58,806 (55408/3396/2; 7,480,606) | 4,521,576 | 3,920 / 224 | 224 | 0 | 0 | 0 |
| $\{K_2>0\}$ (87) | 0 | 4814 | v3 | 4 | 1,638,444 | 1,464,196 | 0 (0/0/0; 0) | 0 | 11,984 / 1,024 | 1,024 | 0 | 0 | 0 |
| $\{K_2>4380\}$ (83) | 4380 | 4814 | v3 | 4 | 2,490,492 | 1,464,196 | 0 (0/0/0; 0) | 811,518 | 11,984 / 1,024 | 1,024 | 0 | 0 | 0 |
| $\{K_2>f\}$ plus the partitions with $K_2\in\{4380\}$ (57) | 4710 | 4814 | v2 | 2 | 3,757,932 | 627,364 | 11,592 (11592/0/0; 426,352) | 2,928,054 | 11,984 / 512 | 512 | 0 | 0 | 0 |
| $\{K_2>f\}$ plus the partitions with $K_2\in\{4380\}$ (57) | 4710 | 4814 | v3 | 2 | 4,065,196 | 731,890 | 11,956 (11956/0/0; 437,180) | 3,101,198 | 11,984 / 512 | 512 | 0 | 0 | 0 |
| $\{K_2>0\}$ (87) | 0 | 4795 | v3 | 2 | 834,982 | 762,714 | 0 (0/0/0; 0) | 0 | 21,392 / 824 | 824 | 0 | 0 | 0 |

  In every run the reported set equals the truth exactly (lost 0, extra 0), and the analogue of Proposition 2 holds on every partition above $\tau$. Runs with clamps, with leaves of type (ii), with superset lists and with ties at the root (many hyperplanes of equal $K_2$) are included. The v1/v2 definition of cap ("cap = v2") discards more nodes than the v3 definition (same list and thresholds: fewer nodes and fewer complete leaves in the rows "v2"), but in these toy instances none of the additionally discarded nodes contained a partition above $\tau$. The error of v1/v2 is therefore established by the argument of Section 5, not by a lost partition in the toy.

**What the toy test does and does not show.** It exercises the logic of Section 4 (normalisation, block identification, clamps, caps, leaves) on a complete ground truth; it is one level pair lower and says nothing about an implementation at level 6.

## 8. Dependencies on `reductions/d6-feasibility.md`

`d6-light.md` (Sections 1 to 4) depends on exactly these statements:
1. Section 1 of `d6-feasibility.md`: the definitions ($H_d$, $\mathrm{osc}_S$, $\omega_d$, $\beta_d$, $P|_T$ and its law).
2. (F1): $\max H_D$ is attained on pair-free partitions; restrictions of pair-free partitions are pair-free. Used in Lemma 1(a) through Corollary 3.
3. (F2) = (L5), the refined hyperplane average: at $d=6$ in Lemma 1(b); at $d=7,\dots,D$ inside Corollary 3.
4. Theorem 1 (inheritance $\omega_d(P)\ge\omega_{d-1}(P|_T)$): at $d=6$ in Lemma 1(b) and in test 3; at $d=7,\dots,D$ inside Corollary 3. Theorem 1 rests on (F3).
5. Theorem 2 and Corollary 3, the latter with $e=6$, $D\ge10$, $c=\frac{103}{186\cdot13440}$.
6. Section 3: the values $13440\beta_j$ and $\Gamma_{10}\ge\frac{589}2$.
7. Corollary 4, item 1 (the engine's $\mathcal K$ for $\Gamma$ is $13440H_5-\frac{\Gamma-224}{31}\omega_5$): only to identify $K_5$ with the quantity the $d=5$ engine certifies (Section 3 of `d6-light.md`).
8. The hint lemma $V_2\le\max_PH_D(P)$ (`reductions/hint-framework.md`).

Not used: Proposition 5, Sections 6 to 8 of `d6-feasibility.md` (they enter only the "expected list sizes" and the assessments).

I was asked not to re-verify `d6-feasibility.md`; while reading I nevertheless re-derived (F1) (above), (F2) (take a maximiser $x_+$ and a minimiser $x_-$ of $c_U$; the hyperplane $(x_++x_-)^\perp$ has $c^T_U(x_+)=c^T_U(x_-)$, which gives a deficit $\mathrm{osc}_T(U)\ge\min_T\mathrm{osc}_T(U)$ in the sum of the two one-sided hyperplane averages; then the symmetry $U\mapsto U^c$), (F3), Theorems 1 and 2 and Corollary 3, and found no problem. Numerically, (F2) and Theorem 1 at $d=6$ were tested on 68,106 partitions and at $d=3$ on 814,928 (tests C, G).

## 9. Not checked

- That the $d=5$ engine in list mode proves CERT$_f$ (its rules, rule (iv) of G11, that its symmetries lie in $G_5$, that it covers all pair-free partitions with any number of blocks). This is the main open obligation of the method.
- Completeness of the family-A lists, inequivalence of their representatives, and the conjecture $\max K_5=\frac{2351283}{496}$.
- Any implementation of the gluing search (none exists yet), the cost estimates, and the optional stabiliser reduction at the root (not specified).
- Sections 5, 6 and 7 of `d6-light.md` (functionals $E_j$, pair term, loss analysis); in Section 6a the estimate of the saving and the items "why nothing stronger is available".
- The hint lemma and `d6-feasibility.md` beyond the re-derivation described in Section 8.

## 10. Section 6a (pruned lists) [proven, no numerics]

- **"What is valid".** With $\mathcal L'$ closed under $G_5$ and CERT$'_{f,\tau}$ (for every pair-free level-6 $P$ with $K_6(P)>\tau$ and every $T$: $K_5(P|_T)>f\Rightarrow P|_T\in\mathcal L'$) and $M\ge K_5$ of every restriction of such a $P$: Theorem 3 and Proposition 4 remain true, because their proofs apply the two list properties only to hyperplanes of a $P$ with $K_6(P)>\tau$ (root: $K_5>\tau\ge f$, so in $\mathcal L'$; children: member or not; tests 1 to 3: non-member $\Rightarrow K_5\le f$, member $\Rightarrow$ candidate with $K_5\le K_5(Q_0)$). **Remark:** Proposition 2 does not hold "verbatim": its hypothesis is "$\frac1{63}\sum_TK_5(P|_T)>\tau$", and CERT$'$ says nothing about such $P$ unless $K_6(P)>\tau$. Under CERT$'$ Proposition 2 must be stated for $P$ with $K_6(P)>\tau$; this is the only way it is used, so nothing breaks. Likewise the case $M\le f$ of Theorem 3 must be argued for a counterexample $P$ (its restrictions are $\le M$), not for every $P$.
- **Frame criterion.** For a counterexample $P$ and a hyperplane $T_0$ with the largest $K_5$: $K_5(P|_{T_0})>\tau$ (Lemma 1(b)); for $T\ne T_0$, $(P|_T)|_{T\cap T_0}=(P|_{T_0})|_{T\cap T_0}$, so $P|_T$ has a hyperplane restriction equal, up to the identifications (elements of $GL(4,2)\subset G_4$), to one of $Q_0=P|_{T_0}$. Hence CERT$'$ holds for the stated $\mathcal L'$, which is closed under $G_5$ (the stabiliser of a hyperplane in $G_5$ induces elements of $G_4$ on it). Correct. $\tau-f=\frac8{55}(M-\tau)$ is correct for $k=2$.
- "Why nothing stronger is available" (items 1 to 3) is an assessment; item 1 uses the gluing statement of Section 6, which I did not check.

## 11. Minor remarks (no effect on the verdict)

1. `d6-feasibility.md` Section 7 says every known optimum of level 6 has the hyperplane profile "$48\times4745.32$, $12\times4735.16$, $3\times$ low". Exact evaluation: this holds for $P_6$ and 18 partitions of `affine_d6.json`; the other 14 have 48 at $\frac{147105}{31}$, 4 at $\frac{146790}{31}=4735.16$, **8 at $\frac{293475}{62}=4733.47$**, and 3 low (between $\frac{140595}{31}=4535.3$ and $\frac{141750}{31}=4572.6$). The 48 top hyperplanes and "15 non-top" are common to all 33.
2. Summary row 3 lists $k=1,2,4,8$; Theorem 3 also allows $k=16$ and $k=0$.
3. In the finer tie rule, a completed hyperplane whose restriction is not in $\mathcal L$ has no orbit; it is then never rejected by that rule (its $K_5\le f<K_5(Q_0)$). Worth one sentence for implementers.

## 12. Files

`verification2/d6-light-check-code.zip`: `ref.py`, `ev.cpp`, `lib.py`, `xcheck.py`, `test_lemma1.py`, `test_lemma1.log`, `linalg.cpp`, `linalg.log`, `test_famA.py`, `test_famA.log`, `test_climb.py`, `test_climb.log`, `test_geometry.py`, `test_geometry.log`, `brute3.cpp`, `brute3.log`, `toy_search.py`, `toy_settings*.txt`, `toy*.log`, `README.txt` (how to run). Run times on 4 cores: cross-check 30 s, main test 25 s, adversarial search 2.5 min, linear algebra 20 min, brute force of level 3 under 2 min, toy searches 1 to 10 min each.
