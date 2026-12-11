# Limits of single-level hints, and notes for the solvers

Author: structure agent. Labels: **[proven]**, **[computed]**, **[conjecture]**. Notation as in `structure/construction.md`. Scripts are in `structure/code-and-data.zip`.

## Part A. Limits

### A1. Uniform column weights are optimal on the affine columns [proven]

For a probability vector $\pi$ on $\Lambda_d^\circ$ let $V(\pi)=\max_P\mathbb E\max_x\sum_{\ell\in U}\pi_\ell\,\mathbf 1[\ell(x)=1]$ (the weighted hint bound of `literature/summary.md` Section 3.3). Then $V(\pi)\ge V(\text{uniform})=\max H_d$.

*Proof.* For fixed $P$ the objective is a maximum of linear functions of $\pi$, so $V$ is convex. $\mathrm{AGL}(d,2)$ acts on labels by $(a,b)\mapsto(Ma,\ b+a\cdot c)$; this permutes the points, so $V(g\pi)=V(\pi)$. The action is transitive on $\Lambda_d^\circ$ ($GL$ is transitive on $a\neq0$, and a translation with $a\cdot c=1$ flips $b$), so the average of $g\pi$ over the group is uniform, and by convexity $V(\text{uniform})\le V(\pi)$. $\square$

### A2. A barrier in the number of rows [proven]

**Theorem.** Let $M$ be a 0/1 matrix with $m\ge4$ rows in which every column has exactly $m/2$ ones (a hint with uniform row distribution). Then
$$\mathrm{Value}(M)\ \ge\ \frac7{20}+\frac3{40(m-1)}.$$

So no hint of this kind with $m$ rows can prove a bound below $\frac7{20}+\frac3{40(m-1)}$; a target $\frac7{20}+\varepsilon$ needs $m\ge1+\frac3{40\varepsilon}$ rows ($\varepsilon=10^{-3}$: $m\ge76$). The affine family has excess $\frac1{10m}$, within a factor $\frac43$ of this barrier, with only $2m-2$ columns. Checks: $m=4$: the bound is $\frac38$, which is the exact value of the $4\times6$ hint (tight); $m=6$: $0.365$ (best known value of $U_6$: $\ge0.365625$); $m=8$: $\frac{101}{280}=0.360714$ (exact optimum for 8 rows: $\frac{81}{224}=0.361607$); $m=16$: $0.355$ (affine: $0.35625$). For a row distribution with rational weights $k_r/K$, replace each row by $k_r$ copies; the value does not change and the bound holds with $K$ in place of $m$.

*Proof.* In the hint game for $M$ (column $J$ uniform, rows $R_1,R_2,\dots$ i.i.d. uniform and public, $X_i=M_{R_iJ}$, B's stack $Z$ i.i.d. fair), every strategy wins with conditional probability at most $\mathrm{Value}(M)$ given $R$ (hint lemma), hence with probability at most $\mathrm{Value}(M)$ overall. So the overall winning probability of any explicit strategy of the hint game is a lower bound for $\mathrm{Value}(M)$.

*Strategy.* Fix an ordered triple $\rho=(r_1,r_2,r_3)$ of distinct rows. Let $I_k$ be the first odd position with $R_{I_k}=r_k$, and let both players renumber A's stack as $Y=(X_{I_1},X_{I_2},X_{I_3},X_2,X_4,X_6,\dots)$ (both know $R$). Given $J=j$, the first three entries are $(M_{r_1j},M_{r_2j},M_{r_3j})$, and the others are i.i.d. fair bits (column $j$ is balanced and the even rows are i.i.d. uniform and independent of the odd ones). Hence: the first triple of $Y$ has the law $q_\rho$ of the pattern of a uniform column on the rows $r_1,r_2,r_3$, and the rest of $Y$ is i.i.d. fair and independent of the first triple; $Z$ is i.i.d. fair and independent of $Y$. The players use the block strategy $S$ of Buhler et al. with disjoint triples on $(Y,Z)$: each player finds the partner's first non-monochromatic triple, say number $k$, and names a position in the own triple number $k$ (A: the $j$ with partner's hat $j$ black and hat $j-1$ white; B: the $j$ with partner's hat $j$ black and hat $j+1$ white).

*Value $W(q)$ of $S$ when A's first triple has law $q$.* Let $p$ be A's first triple and $\zeta$ B's first triple (uniform).
- $p,\zeta$ both non-monochromatic: as in Prop. 7 of `construction.md`, the winning probability is $\frac13$ if $p$ has one black hat and $\frac12$ if it has two.
- $p$ non-monochromatic, $\zeta$ monochromatic: B names a hat of his first triple, black iff $\zeta=111$ (probability $\frac12$); A names a hat of a later triple of hers, which is a fair bit independent of everything B's choice depends on: $\frac14$.
- $p$ monochromatic of colour $c$, $\zeta$ non-monochromatic: A's hat has colour $c$; B names a hat of a later triple of his, fair and independent: $\frac c2$.
- both monochromatic: the game continues on fresh i.i.d. stacks: $\frac7{20}$.

With $q_1,q_2$ the probabilities of one, two black hats and $q_m=q(000)+q(111)$:
$$W(q)=\tfrac34\big(\tfrac{q_1}3+\tfrac{q_2}2\big)+\tfrac1{16}(1-q_m)+\tfrac38q(111)+\tfrac7{80}q_m .$$
(For uniform $q$ this is $\frac7{20}$. [computed] `nogo_check.py` confirms the four cases by exact enumeration with finite tails.)

*Averaging.* $W$ is affine in $q$, so $\max_\rho W(q_\rho)\ge W(\bar q)$ with $\bar q$ the average of $q_\rho$ over all ordered triples of distinct rows. A column with $m/2$ ones seen on a random triple of distinct rows gives a hypergeometric pattern: $\bar q(111)=\bar q(000)=\frac{m-4}{8(m-1)}$ and $\bar q_1=\bar q_2=\frac{1-\bar q_m}2$, $\bar q_m=\frac14-\frac3{4(m-1)}$. Then $W(\bar q)=\frac38(1-\bar q_m)+\frac{11}{40}\bar q_m=\frac38-\frac{\bar q_m}{10}=\frac7{20}+\frac3{40(m-1)}$. $\square$

The mechanism is general: balanced columns force the hats at distinct rows to be negatively correlated ($-\frac1{m-1}$ on average), so a triple of distinct rows is monochromatic less often than $\frac14$, and the players gain $\frac1{10}$ of the deficit. This complements the reductions agent's finite-posterior no-go: within i.i.d.-row hints the correction is $\Omega(1/m)$ in the number of rows, whatever the columns.

### A3. Do the virtual XOR hats help? 

$\mathrm{ext}_d\ge V^{(d+1,\infty)}\ge V_2^{(d+1)}$ (Prop. 8 of `construction.md`), with equality throughout for $d\le4$ [proven given the verified $\max H_3$, $\max H_4$]. In general, equality is implied by the pattern conjecture (the strategies of Prop. 7 use real hats only) and is open otherwise. If $\mathrm{ext}_d=V^{(d+1,\infty)}$ for all $d$, then $L=V_2$, i.e. the affine family converges to the true value. Note that for an individual partition the best response can need virtual hats: the non-blind $d=3$ optimum with block sizes $(4,4,2,2,2)$ is an example (its best response uses the points $(1,y)$, $y\ne0$).

---

## Part B. Notes for the solvers

### B1. Targets in three equivalent forms

$\max H_5=\frac{1401}{3968}\iff\mathrm{ext}_5=\frac{1433}{4096}\iff\max_P\mathbb E\max_x\hat f_U(x)=\frac{409}{32}$. In the units $1/13440$ used by [Y]: $4745.32$. By Lemma 1 any bound $\max H_5\le\tau$ also gives $V_2^{(6)}\le(62\tau+\frac12)/64$.

### B2. What the optimum set and the spectrum should look like at $d=5$ [conjecture, with exact evidence at $d=4$]

- 2-blind partitions need not be searched: their maximum is known in closed form for every $d$ (Theorem 4 of `construction.md`): at $d=5$ it is $\frac{21}{64}+\frac{\mathrm{ext}_3}{16}=\frac{1433}{4096}$, i.e. $H_5=\frac{1401}{3968}$ exactly. **A proof of $\max H_5=\frac{1401}{3968}$ only has to exclude partitions that are not blind with respect to any of the 1240 affine planes.** (Blindness with respect to a plane $\Pi$: any two labels with the same non-constant restriction to $\Pi$ are in the same block.)
- Value of a blind partition with a triple top: $H_5=\frac{5280+s}{15872}$ with $s=896\,H_3(P')$. With the $d=3$ spectrum $s=324,322,321,320,\dots$ this gives $H_5\cdot13440=4745.32,\ 4743.63,\ 4742.78,\ 4741.94,\dots$.
- At $d=4$ the analogous statement is exact: the two top levels (4788, 4781) consist only of blind partitions, the third (4774) has 43 blind and 14 non-blind orbits, and below it nothing is blind. If $d=5$ behaves the same way, the first non-blind value is at most about $4742.8$.
- Size of the plateau: the blind family gives $9{,}234{,}964{,}480$ partitions of value exactly $\frac{1401}{3968}$ (if the pattern holds; counted as descriptions (plane, top, $P'$, spreading), which are unique at $d=3,4$), and $d=3$ shows that non-blind optima can exist in odd dimension. A search with threshold exactly at the optimum must cope with this plateau; `lift_family.py` (`lifts_with_merging`) generates the family for testing.

### B3. A refinement of the hyperplane-average inequality [proven]

For a kept set $U$ and a hyperplane $T$ of the coefficient space let $\mathrm{osc}_T(U)=\max_y c^T_U(y)-\min_y c^T_U(y)$, where $c^T_U$ counts the kept labels with $a\in T$ (the restricted $d-1$ game). Then for every partition $P$ of $\Lambda_d^\circ$, $m=2^d\ge4$,
$$H_d(P)\ \le\ \frac1{m-1}\sum_TH_{d-1}(P|_T)\ -\ \frac{\mathbb E_U\big[\min_T\mathrm{osc}_T(U)\big]}{2(m-1)(m-2)} .$$

*Proof.* Let $g(x)=\hat f_U(x)=2c_U(x)-|U|$ and, for $T=t^\perp$, $g_T(x)=\sum_{a\in T}f_U(a)(-1)^{a\cdot x}=\frac12(g(x)+g(x+t))=2c^T_U(x)-|U_T|$. Let $x_+,x_-$ be a maximiser and a minimiser of $g$. Using $\sum_xg(x)=mf_U(0)=0$,
$$\sum_{t\ne0}\big[g_T(x_+)-g_T(x_-)\big]=\tfrac12\big[(m-1)(g(x_+)-g(x_-))-g(x_+)+g(x_-)\big]=\tfrac{m-2}2\,\mathrm{osc}(g).$$
Each summand is at most $\mathrm{osc}(g_T)=2\,\mathrm{osc}_T(U)$, and the summand for $t_0=x_++x_-$ vanishes because $g_{T_0}(x_+)=g_{T_0}(x_-)$. Hence $\frac{m-2}2\mathrm{osc}(g)\le2\sum_T\mathrm{osc}_T(U)-2\min_T\mathrm{osc}_T(U)$. By the complement symmetry ($U^c\sim U$, $g_{U^c}=-g_U$, also inside each $T$), $\mathbb E\max_xc_U=\frac{m-1}2+\frac14\mathbb E\,\mathrm{osc}(g)$ and $\mathbb E\max_yc^T_U=\frac{m-2}4+\frac12\mathbb E\,\mathrm{osc}_T$. Substituting $n_dH_d=\mathbb E\max c_U$ and $n_{d-1}H_{d-1}(P|_T)=\mathbb E\max c^T_U$ gives the claim. $\square$

[computed] (`exp_refined_frame.py`, exact; 440 random partitions, no violation.) How much of the loss of the plain average it recovers (units $1/896$ for $d=3$, $1/13440$ otherwise):

| partition | exact $H_d$ | hyperplane average | refined bound |
|---|---|---|---|
| $P_3$ | 324 | 328 | 324 (tight) |
| $P_4$ | 4788 | 4824 | 4788 (tight) |
| $P_5$ | 4745.32 | 4764.97 | 4747.36 |
| [Y] 8-block, $d=5$ | 4745.32 | 4764.74 | 4748.26 |

So on the optimal partitions the correction term $\mathbb E\min_T\mathrm{osc}_T$ accounts for 90% of the gap between the hyperplane average and the truth at $d=5$ (all of it at $d=3,4$). The pure hyperplane average cannot go below about 4766 at $d=5$ ([Y]); a bound that also controls $\mathbb E\min_T\mathrm{osc}_T$ from below could. For a partial partition a valid lower bound is $\min_T\mathrm{osc}_T(U)\ge\min_T\big(\mathrm{osc}_T(U_{\rm placed})-\#\{\text{unplaced labels with }a\in T\}\big)^+$ (an unplaced label changes each count by 0 or 1), and $\min_T\mathrm{osc}_T(U)\ge1$ as soon as the set of $a$ with exactly one of $(a,0),(a,1)$ kept meets every hyperplane. The exact pointwise form $\frac{m-2}2\mathrm{osc}(g)\le2\sum_{T\ne T_0(U)}\mathrm{osc}_T(U)$ is the stronger statement if a coupled evaluation over $U$ is affordable.

### B4. Range form

$\max_xc_U-\min_xc_U=\max_{t\ne0}\max_x\big(2c_{U,t}(x)-|U_t|\big)$, where $U_t$ are the kept labels with $a\cdot t=1$ (Lemma 2): only the labels over one affine hyperplane of the coefficient space matter for each $U$, and $\mathbb E\max_xc_U=\frac n4+\frac12\mathbb E[\max_xc_U-\min_xc_U]$. In an optimal blind partition the maximising $t$ is one of the three points of the plane's direction space whenever the top is not monochromatic.
