# The hint framework: which finite instances bound V_2, and why

Owner: reductions agent. This file is the reference for which instances are legitimate. Status tags: **[proven]** (complete proof in this file), **[verified]** (someone else's proof, checked here), **[computed]** (exact arithmetic, exhaustive), **[conjecture]**.

Code and logs for every number: `reductions/code.zip`.

## 0. Summary

1. **[proven]** General hint lemma (Theorem 1): any 0/1 matrix whose columns of positive weight are balanced under some row distribution, with arbitrary column weights, gives an upper bound on $V_2$ through a maximum over set partitions of the columns. The row distribution enters only through the balance condition.
2. **[verified]** `literature/summary.md` Sec. 3.2 (uniform case) and Sec. 3.3 (weighted case): correct. Section 6 below records the points I checked.
3. **[verified]** `designs/README.md` Lemmas A0, A, B, Propositions 1 and 2, Corollaries 3, 4, 5: correct. I re-evaluated the five partitions of $U_8$ in `designs/partitions/allbalanced_m8.json` with independent code: all give exactly 81/224.
4. **[proven]** Extensions: signed column weights (Theorem 2, with its LP dual), hints on both stacks (Theorem 3), Lipschitz dependence on the weights (Lemma 7).
5. **[proven]** None of these extensions can go below $v(N)$ = Value($U_N$), where $N$ is a common denominator of the row distribution. See `reductions/no-go.md` for why the gap of order $1/N$ is intrinsic to hint arguments.

## 1. The game

Stacks $X=(X_1,X_2,\dots)$ on A and $Z=(Z_1,Z_2,\dots)$ on B, independent i.i.d. fair bits (1 = black). $\lambda$ is the fair-coin measure on $\{0,1\}^{\mathbb N}$. A strategy pair is a pair of measurable maps $f,g:\{0,1\}^{\mathbb N}\to\mathbb N$; A names $f(Z)$, B names $g(X)$;

$$p(f,g)=\Pr[X_{f(Z)}=1,\ Z_{g(X)}=1],\qquad V_2=\sup_{f,g}p(f,g).$$

Finite-height strategies are measurable strategies, so this $V_2$ is at least the supremum over finite heights; Theorem 1 bounds both. Randomised strategies are mixtures of deterministic ones and cannot do better.

## 2. Instances

A **hint instance** (design) is $I=(M,\omega,\rho)$:

- $M$ a 0/1 matrix with rows indexed by a finite or countable set $\mathcal R$ and columns by a finite or countable set $C$;
- $\omega$ a probability distribution on $C$ (column weights);
- $\rho$ a probability distribution on $\mathcal R$ (row weights);
- **balance**: $\sum_r\rho_rM_{rj}=\tfrac12$ for every column $j$ with $\omega_j>0$.

For a map $P:C\to\mathbb N$ (B's hat as a function of the column; equivalently a set partition of the columns, block $=P^{-1}(k)$) and i.i.d. fair bits $\kappa_1,\kappa_2,\dots$ (block $k$ is *kept* iff $\kappa_k=1$) put

$$\Phi_I(P)=\mathbb E_\kappa\ \sup_{r\in\operatorname{supp}\rho}\ \sum_{j\in C}\omega_jM_{rj}\,\kappa_{P(j)},\qquad \mathrm{Val}(I)=\sup_P\Phi_I(P).$$

## 3. Theorem 1 (hint lemma, general form) [proven]

**Theorem 1.** For every hint instance $I$: $V_2\le\mathrm{Val}(I)$.

*Proof.* Take independent random objects: $J\sim\omega$; $R=(R_1,R_2,\dots)$ i.i.d. $\sim\rho$; $Z\sim\lambda$. Define $X_i=M_{R_i,J}$.

*Step 1: $(X,Z)\sim\lambda\otimes\lambda$.* Fix $j$ with $\omega_j>0$. Conditionally on $J=j$ the bits $X_i=M_{R_i,j}$ are functions of the i.i.d. $R_i$, hence i.i.d., and $\Pr[X_i=1\mid J=j]=\sum_r\rho_rM_{rj}=\tfrac12$. So the conditional law of $X$ given $J=j$ is $\lambda$ for every such $j$; hence $X\sim\lambda$ (and $X$ is independent of $J$). $Z$ is independent of $(J,R)$, hence of $X$.

*Step 2: condition on the row sequence.* Let $(f,g)$ be any strategy pair of the original game. By Step 1,
$p(f,g)=\Pr[X_{f(Z)}=1,\ Z_{g(X)}=1]$. The indicator is a jointly measurable function of $(R,J,Z)$, so by Fubini
$p(f,g)=\mathbb E_R\big[q(R)\big]$ with $q(r)=\Pr[X_{f(Z)}=1,\ Z_{g(X)}=1\mid R=r]$ computed under $J\sim\omega$, $Z\sim\lambda$ independent (they are independent of $R$).

Fix a sequence $r$ all of whose entries lie in $\operatorname{supp}\rho$ (this holds almost surely). For a column $j$ write $x^{(j)}=(M_{r_i,j})_{i\ge1}$ for the stack A would wear, and define $P_r(j)=g(x^{(j)})\in\mathbb N$. Then

$$q(r)=\mathbb E_Z\sum_j\omega_j\,M_{r_{f(Z)},\,j}\;Z_{P_r(j)}\ \le\ \mathbb E_Z\sup_{t\in\operatorname{supp}\rho}\sum_j\omega_jM_{tj}Z_{P_r(j)}=\Phi_I(P_r)\le\mathrm{Val}(I),$$

because $r_{f(Z)}$ is some row in $\operatorname{supp}\rho$, and $(Z_k)_k$ are i.i.d. fair, so $(Z_{P_r(j)})_j$ has exactly the law of $(\kappa_{P_r(j)})_j$. Integrating over $r$ gives $p(f,g)\le\mathrm{Val}(I)$. $\square$

### Delicate points

- **D1. No "hint game" is needed.** The proof is the decomposition $\lambda=\mathbb E_R\big[\sum_j\omega_j\delta_{x^{(j)}(R)}\big]$ (Step 1) followed by "sup of an average $\le$ average of sups". The story "the referee reveals $R$ to both players and $J$ to B" is an interpretation: in that game A may use $F(Z,R)$ and B may use $G(X,R,J)$, and the same computation gives value $\le\mathrm{Val}(I)$ for every $r$. So B's strategy may depend on the row sequence and A's on everything she sees; the bound holds conditionally on each realisation of $R$.
- **D2. Original strategies are simulated by ignoring $R$**; the only thing needed is that $(X,Z)$ has the original law, which is Step 1.
- **D3. Why a partition.** For fixed $r$, B's hat is a function of the column only. Columns sent to the same hat share one coin, different hats have independent fair coins. Nothing else about B's infinite stack matters, so B "needs" at most $|C|$ hats and deep picks of B are harmless. A's deep picks are harmless because her hat at position $i$ is the row $r_i$, one of the rows in $\operatorname{supp}\rho$.
- **D4. Role of $\rho$.** It appears only in the balance condition and in the range of the supremum. Rows outside $\operatorname{supp}\rho$ can be dropped. Keeping extra rows (any superset of $\operatorname{supp}\rho$) is still a valid, weaker bound.
- **D5. Balance is needed only for columns of positive weight** (zero-weight columns never occur). It is needed for *every* such column, exactly. An unbalanced column $j$ makes $X\mid J=j$ an i.i.d. Bernoulli($p_j$) stack, which is singular to $\lambda$; there is no approximate version of Step 1 (see Theorem 2 for what can replace it).
- **D6. Equality.** With the story of D1 the hint game has value exactly $\mathrm{Val}(I)$ when the supremum is attained: B plays an optimal $P$; A, seeing which blocks are kept, wants row $t^*(\kappa)$ and names the first index $i$ with $R_i=t^*$, which exists almost surely. So $\mathrm{Val}(I)$ cannot be lowered without changing the instance.
- **D7. Measurability.** $f,g$ measurable makes the win indicator jointly measurable in $(R,J,Z)$. $P_r$ need not depend measurably on $r$: the inequality $q(r)\le\mathrm{Val}(I)$ is pointwise and $q$ is measurable by Fubini.
- **D8. Finite heights.** With stacks of height $h$ A can only name rows among $r_1,\dots,r_h$; the bound is the same.

## 4. Solver-ready statement

**Input.** Integers $n$ (columns), $m$ (rows); a 0/1 matrix $M\in\{0,1\}^{m\times n}$; positive integer column weights $w_1,\dots,w_n$, $W=\sum_jw_j$.

**Legitimacy certificate.** Positive integers $p_1,\dots,p_m$ with $2\sum_rp_rM_{rj}=\sum_rp_r$ for every column $j$ (exact integer check). If such $p$ exists only with some $p_r=0$, either delete those rows or keep them (both are valid; deleting gives the better bound).

**Objective.** For a set partition $P=\{B_1,\dots,B_k\}$ of $\{1,\dots,n\}$ let $a_\ell(r)=\sum_{j\in B_\ell}w_jM_{rj}$ and

$$F(P)=\sum_{S\subseteq\{1,\dots,k\}}\ \max_{1\le r\le m}\ \sum_{\ell\in S}a_\ell(r)\in\mathbb Z,\qquad \mathrm{Value}(P)=\frac{F(P)}{2^k\,W}.$$

**Bound.** $V_2\le\max_P\mathrm{Value}(P)$, the maximum over all set partitions of the columns. (To compare partitions with different $k$ in integers, compare $F(P)\,2^{n-k}$.)

**Reductions that do not change the maximum** (Section 5): merge identical columns and add their weights (Lemma 2); delete a row that is pointwise $\le$ another row (Lemma 1); a block never needs to contain a column together with its complement (`literature/summary.md` Sec. 3.5; the proof there uses only that the pair covers every row exactly once, so with weights it applies to complementary columns of *equal* weight).

**A lower limit for any solver.** $\max_P\mathrm{Value}(P)\ge V_2\ge7/20$ for every legitimate instance. A computed maximum below $7/20$ means the instance or the code is wrong.

Instance file format used by my brute-force tools (`exhaust.cpp`): first line `n m`, second line the weights, then $m$ lines of $n$ characters 0/1.

## 5. Structural lemmas [proven]

Fix the rows; write $\Phi(P;\omega)$ and $\mathrm{Val}(\omega)$. All statements hold for arbitrary non-negative weight vectors $\omega$ (not necessarily of total mass 1); the objective is positively homogeneous of degree 1 in $\omega$.

**Lemma 1 (rows).** Adding rows cannot decrease $\mathrm{Val}$. If row $r$ satisfies $M_{rj}\le M_{r'j}$ for all columns $j$ with $\omega_j>0$, deleting $r$ does not change $\mathrm{Val}$. *Proof.* The maximum over rows is monotone in the row set, and $r$ never beats $r'$. $\square$

**Lemma 2 (duplicate columns).** If columns $j,j'$ are equal on all rows, then some optimal partition has them in the same block; so merging them (adding weights) preserves $\mathrm{Val}$, and so does splitting a column into copies. *Proof.* Let $P$ put $j$ in block $a$ and $j'$ in block $b\ne a$. For $u,v\ge0$ let $\psi(u,v)$ be the objective when $j$ has weight $u$ in block $a$ and $j'$ has weight $v$ in block $b$; $\psi$ is an expectation of maxima of linear functions of $(u,v)$, hence convex. On the segment $u+v=\omega_j+\omega_{j'}$ a convex function is maximal at an endpoint; the endpoints are the partitions with both columns in $a$, respectively in $b$ (a weight-0 column does not matter). $\square$

**Lemma 3 (subadditivity and convexity in the weights).** For any partition $P$ and weight vectors $\omega^1,\dots,\omega^t\ge0$: $\Phi(P;\sum_i\omega^i)\le\sum_i\Phi(P;\omega^i)$. Hence $\mathrm{Val}$ is convex and positively homogeneous, and for $\omega=\sum_i\lambda_i\omega^i$:
$$\mathrm{Val}(\omega)\ \le\ \max_P\sum_i\lambda_i\,\Phi(P|_{\operatorname{supp}\omega^i};\omega^i)\ \le\ \sum_i\lambda_i\mathrm{Val}(\omega^i).$$
*Proof.* $\max_r\sum_i(\cdot)\le\sum_i\max_r(\cdot)$ for every realisation of the kept set; take expectations. $\square$
Remarks. (a) For fixed $P$ the objective is **convex, not linear**, in $\omega$ (the maximum over rows is inside). (b) Every sub-instance (a subset of columns with any weights, rows restricted to their traces) is itself legitimate, so every term on the right is $\ge V_2$. (c) The hyperplane and frame averaging inequalities of the affine family are the middle expression for the uniform decomposition into subspaces; see `reductions/inequalities.md`.

**Lemma 4 (symmetrisation).** If a group $\Gamma$ of permutations of the rows maps the column set to itself, then $\mathrm{Val}(\bar\omega)\le\mathrm{Val}(\omega)$ for the $\Gamma$-average $\bar\omega$ of $\omega$. *Proof.* Relabelling rows does not change $\mathrm{Val}$, so $\mathrm{Val}(\gamma\omega)=\mathrm{Val}(\omega)$; apply Lemma 3. $\square$

**Lemma 5 (optimal designs for a given denominator)** [= designs Propositions 1 and 2, verified]. Let $U_N$ be all columns of length $N$ with $N/2$ ones, uniform weights, $v(N)=\mathrm{Val}(U_N)$. (i) Every instance on $N$ uniform rows has value $\ge v(N)$. (ii) Every instance whose row distribution is $p/N$ with integers $p_r$ has value $\ge v(N)$. (iii) $v(kN)\le v(N)$. (iv) If some $\rho$ balances a finite instance, a rational one does, so every finite instance has value $\ge v(N)$ for some even $N$.

**Lemma 6 (complementary columns)** [verified, `literature/summary.md` Sec. 3.5]. If the instance contains a column and its complement with equal weights, some optimal partition has them in different blocks.

**Lemma 7 (Lipschitz).** $|\mathrm{Val}(\omega)-\mathrm{Val}(\omega')|\le\tfrac12\|\omega-\omega'\|_1$. *Proof.* For every partition and kept set, $|\max_r\sum_j\omega_jM_{rj}\kappa_{P(j)}-\max_r\sum_j\omega'_jM_{rj}\kappa_{P(j)}|\le\sum_j|\omega_j-\omega'_j|\kappa_{P(j)}$, whose expectation is $\tfrac12\|\omega-\omega'\|_1$. $\square$

**Lemma 8 (constant columns are additive).** If column $j_1$ is all ones and $j_0$ is all zeros, then for every partition $\Phi(P;\omega)=\Phi(P|_{C\setminus\{j_0,j_1\}};\omega)+\tfrac12\omega_{j_1}$. *Proof.* $j_1$ adds $\omega_{j_1}\kappa_{P(j_1)}$ to every row, whatever its block; $j_0$ adds nothing. $\square$ (Such columns are not balanced; the lemma is used for the unbalanced "extended" games in `reductions/inequalities.md`.)

## 6. Verdicts on proofs written by other agents

**`literature/summary.md` Sec. 3.2 (uniform matrix hint).** Correct. The steps I checked: the law of $(X,Z)$ (their sentence "for each fixed $J=j$ the bits are i.i.d. fair"); that B's choice for fixed $R$ is a function of $J$ alone (true once $J$ is revealed to B; without revealing $J$ it is a function of $X$, which for fixed $R$ is a function of $J$, so nothing changes); independence of the kept indicators of distinct blocks; conditional independence of $J$ and $Z$ given $R$. The remark "allowing A every row of $M$, whether or not it occurs in $R$, only increases the bound" is right and is why the formula has a maximum over all rows.

**Sec. 3.3 (weights $\rho$ on rows, $\pi$ on columns).** Correct; it is Theorem 1 above with $\omega=\pi$. Two refinements, both already implicit there: balance is needed only for columns with $\pi_j>0$; the maximum may be restricted to $\operatorname{supp}\rho$. The sentence "the admissible hints are exactly the 0/1 matrices whose columns lie in a hyperplane $\{c:\langle\rho,c\rangle=\tfrac12\}$" is the right description of legitimacy for this construction; Theorem 2 below enlarges the family (signed weights) without lowering the best achievable value.

**Sec. 3.5, complementary columns.** Correct (I re-derived the four-state average). With weights it needs the two complementary columns to have equal weight.

**Sec. 4.2, hyperplane averaging and symmetry.** Correct; averaging is Lemma 3 for a uniform cover. The swap symmetry $b\mapsto b\oplus1$ is correct as stated (it is not induced by a row permutation; the argument through $\mathbb E\max c_U=\mathbb E|U|-\mathbb E\min c_{U}$ and $U^c\overset{d}{=}U$ is right because every row is covered by exactly half of the labels).

**`designs/README.md`.** Lemma A0 (zero-weight columns): correct. Lemma A (mixtures): correct, same as Lemma 3. Lemma B: correct; (ii) is stated as an inequality, and equality in fact holds (Lemma 2). Proposition 1 ($U_m$ optimal on $m$ uniform rows): correct; the one step worth spelling out is $\mathrm{Val}(U_m,\omega^s)=\mathrm{Val}(U_m,\omega')$, which holds because the weighted instance $(U_m,\omega^s)$ is $(U_m,\omega')$ with its rows permuted by $s^{-1}$. Proposition 2 (rational rows): correct. Corollary 3 ($v(8)=81/224$): correct given the exhaustive value of affine $d=3$ (which I also reproduced: 190,899,322 partitions, 81/224) and the explicit partitions, which I re-evaluated exactly with independent code (all five: 81/224). Corollaries 4, 5: correct.

## 7. Theorem 2 (signed column weights) [proven]

For a matrix $M$ and a row distribution $\rho$ let $p_j=\sum_r\rho_rM_{rj}$ be the mass of column $j$.

**Theorem 2.** Let $\omega\in\mathbb R^C$ ($C$ finite) be signed weights such that for every $p\in[0,1]$
$$\sum_{j:\,p_j=p}\omega_j=\begin{cases}1,&p=\tfrac12\\0,&p\ne\tfrac12.\end{cases}$$
Then $V_2\le\max_P\mathbb E_\kappa\max_{r\in\operatorname{supp}\rho}\sum_j\omega_jM_{rj}\kappa_{P(j)}$.

*Proof.* With $R$ i.i.d. $\sim\rho$ and $x^{(j)}=(M_{R_i,j})_i$, the law of $x^{(j)}$ is the i.i.d. Bernoulli($p_j$) measure $\beta_{p_j}$. So for bounded measurable $h$: $\mathbb E_R\sum_j\omega_jh(x^{(j)})=\sum_p\big(\sum_{j:p_j=p}\omega_j\big)\beta_p(h)=\lambda(h)$. Apply this to $h_z(x)=x_{f(z)}z_{g(x)}$ for each $z$ and integrate over $z\sim\lambda$:
$p(f,g)=\mathbb E_R\,\mathbb E_Z\sum_j\omega_jM_{R_{f(Z)},j}Z_{g(x^{(j)})}\le\mathbb E_R\,\Phi(P_R)$, exactly as in Theorem 1 (the bound "value at one row $\le$ maximum over rows" does not need $\omega\ge0$). $\square$

**LP dual.** A hint-game strategy is $s=(P,t)$: a partition and a row $t(\kappa)$ for each kept pattern; its win vector is $c_s(j)=\Pr_\kappa[\kappa_{P(j)}=1,\ M_{t(\kappa),j}=1]$. The value for weights $\omega$ is $\max_s\langle\omega,c_s\rangle$, so by LP duality

$$\min_{\omega\text{ admissible}}\ \max_s\langle\omega,c_s\rangle\;=\;\max\Big\{\gamma:\ \exists\text{ a mixture }\mu\text{ of strategies with }\sum_s\mu_sc_s(j)=\gamma_{p_j}\ \forall j,\ \gamma=\gamma_{1/2}\Big\}.$$

In words: the best signed bound is the largest win probability on the balanced class achievable by a mixed hint-game strategy whose win probability depends on the column only through its mass. (This is the constraint an original strategy satisfies automatically: it cannot distinguish columns of equal density.)

**No gain under symmetry.** If a group of row permutations preserving $\rho$ acts transitively on each mass class of columns, averaging any admissible $\omega$ over the group gives the uniform distribution on the balanced class (Lemma 4 applies verbatim to signed weights). So signed weights cannot beat the uniform non-negative ones. In particular, on $N$ uniform rows with all $2^N$ columns the optimum over signed weights is $v(N)$, and by row duplication **every signed instance with row distribution $p/N$ has value $\ge v(N)$**. Signed weights are legitimate but do not break the $1/N$ floor.

## 8. Theorem 3 (hints on both stacks) [proven]

Let $I=(M,\omega,\rho)$ and $I'=(M',\omega',\rho')$ be hint instances. Then
$$V_2\ \le\ \mathrm{Val}_2(I,I'):=\max_{\varphi:C'\to\mathcal R,\ \psi:C\to\mathcal R'}\ \sum_{j\in C}\sum_{j'\in C'}\omega_j\omega'_{j'}\,M_{\varphi(j'),j}\,M'_{\psi(j),j'}.$$
*Proof.* Draw $J\sim\omega$, $R$ i.i.d. $\rho$, $J'\sim\omega'$, $R'$ i.i.d. $\rho'$, all independent; $X_i=M_{R_i,J}$, $Z_i=M'_{R'_i,J'}$. As in Step 1, $(X,Z)\sim\lambda\otimes\lambda$. For fixed $(r,r')$ and an original pair $(f,g)$ put $\varphi(j')=r_{f(z^{(j')})}$ and $\psi(j)=r'_{g(x^{(j)})}$; the conditional win probability is the double sum. $\square$

This is a finite bilinear problem (A: a map from the columns of $M'$ to the rows of $M$; B: the reverse). It is never better than a one-sided hint: $\mathrm{Val}_2(I,I')\ge\max(\mathrm{Val}(I),\mathrm{Val}(I'))$, since the two-sided game gives the players the information of either one-sided game and more. Its only use is that both sides are finite.

## 9. What is not legitimate

- Matrices with an unbalanced column of non-zero total weight in its mass class (Theorem 2 is the exact boundary: unbalanced columns are allowed only in zero-sum groups of equal mass).
- Fractional entries ("A's hat of type $r$ is black with probability $M_{rj}$ given column $j$"): B sees the realised colours, so he knows more than $J$ and the partition formula no longer bounds his strategies.
- Restricting B's partition (for instance forcing it to ignore part of his information, as in the "blind" problem of `reductions/no-go.md` Sec. 7): this restricts a player and gives no upper bound.
- Truncated games (A or B limited to finitely many genuine hats, no balance): these are lower bounds on $V_2$.
