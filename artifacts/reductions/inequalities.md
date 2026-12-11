# Inequalities between instances, and exact identities for the affine family

Owner: reductions agent. Tags as in `reductions/hint-framework.md`. Nothing here is a new bound on $V_2$; these are tools.

## 1. Averaging in general form [proven]

`hint-framework.md` Lemma 3: for a fixed row set, any partition $P$ and any decomposition $\omega=\sum_i\lambda_i\omega^i$ of the column weights ($\lambda_i\ge0$, $\omega^i\ge0$),
$$\Phi(P;\omega)\ \le\ \sum_i\lambda_i\,\Phi\big(P|_{\operatorname{supp}\omega^i};\omega^i\big).\tag{1}$$
- Which sub-structures: any subsets of columns, with any weights; the rows of a sub-instance are the traces of the original rows (duplicates and dominated rows may be removed). Every sub-instance is legitimate, so each term is $\ge V_2$: averaging alone can never certify a bound below the best sub-instance value; all the gain comes from the fact that one partition $P$ must serve all sub-instances.
- Which weights: any; the frames and hyperplane inequalities of the affine family are (1) for the uniform cover by subspaces of the coefficient space.
- Row prices. For any functions $\nu_i$ on rows with $\sum_i\lambda_i\nu_i(r)=0$ for all $r$,
$$\Phi(P;\omega)\ \le\ \sum_i\lambda_i\,\mathbb E_\kappa\max_r\Big[\sum_j\omega^i_jM_{rj}\kappa_{P(j)}+\nu_i(r)\Big].\tag{2}$$
(Add zero inside the maximum.) The prices may also depend on the kept states, provided the zero-sum condition holds identically; for example antisymmetric "messages" $\mu_{ii'}=-\mu_{i'i}$ that depend only on the kept states of the columns common to sub-instances $i$ and $i'$. With enough dependence this is exact; the art is to keep each term a function of $P$ restricted to one sub-instance. The "coupled bounds" of the $d=5$ search are of this type. **[valid family; not evaluated numerically by me]**

## 2. The affine family in reference coordinates [proven]

Fix $K=d+1$ affinely independent points $x_0,\dots,x_d$ of $\mathbb F_2^d$ (reference hats).

- Label $(a,b)$ $\leftrightarrow$ configuration $c\in\mathbb F_2^K$, $c_i=a\cdot x_i\oplus b$. This is a bijection between affine functions and $\mathbb F_2^K$; the constants are $0^K$ and $1^K$.
- Point $x=\sum_{i\in S}x_i$ $\leftrightarrow$ odd subset $S$; the entry is the parity $\chi_S(c)=\bigoplus_{i\in S}c_i$. So the affine design is: A wears $K$ hats that are not all equal, B sees them, A may bet on the XOR of any odd subset.
- Hyperplane $T=t^\perp$ of the coefficient space $\leftrightarrow$ non-empty even subset $E$ with $t=\sum_{i\in E}x_i$; the labels of $T$ are the configurations with $\chi_E(c)=0$. (Example: $E=\{0,1\}$ is "the first two reference hats are equal".)
- Swap $b\mapsto b\oplus1$ $\leftrightarrow$ $c\mapsto\bar c$.
- Extended game: add the columns $0^K,1^K$. By Lemma 8 of `hint-framework.md` they contribute exactly $0$ and $\tfrac12$ of their weight for every partition, which gives the identity $2m\,\mathrm{ext}_d=n\max H_d+\tfrac12$ (structure agent).

## 3. Fourier form of the affine objective [proven]

For a kept pattern put $\delta(a)=\kappa_{P(a,1)}-\kappa_{P(a,0)}\in\{-1,0,1\}$ for $a\ne0$ and $\hat\delta(x)=\sum_{a\ne0}\delta(a)(-1)^{a\cdot x}$. Then the number of kept labels covering $x$ is $|U|/2+\hat\delta(x)/2$, and
$$H_d(P)=\frac14+\frac{\mathbb E_\kappa\max_x\hat\delta(x)}{4(2^d-1)}.$$
*Proof.* $[a\cdot x\oplus b=1]=(1-(-1)^{a\cdot x+b})/2$; sum over kept labels; $\mathbb E|U|=2^d-1$. $\square$

Uses. (i) $\max_x$ for one kept pattern costs one Walsh–Hadamard transform, $O(m\log m)$ instead of $O(mn)$. (ii) Hyperplane $T=t^\perp$: $\hat\delta_T(x)=\tfrac12(\hat\delta(x)+\hat\delta(x+t))$, and $\sum_{t\ne0}\hat\delta_T(x)=(2^{d-1}-1)\hat\delta(x)$ because $\sum_x\hat\delta(x)=0$. So hyperplane averaging loses, for a given kept pattern, exactly
$$\frac1{2^{d-1}-1}\sum_{t\ne0}\Big[\max_x\tfrac12\big(\hat\delta(x)+\hat\delta(x+t)\big)-\tfrac12\big(\hat\delta(x^*)+\hat\delta(x^*+t)\big)\Big],\qquad x^*=\arg\max\hat\delta,$$
which is zero iff for every direction $t$ the best pair of points at distance $t$ contains $x^*$. Loss occurs only when $\hat\delta$ has two competing peaks that do not involve $x^*$. (iii) $\sum_x\hat\delta(x)^2=2^d\,\#\{a:\delta(a)\ne0\}$ (Parseval): a kept pattern has at most $2^d N_\delta/h^2$ points with $\hat\delta\ge h$.

## 4. Restart inequalities [proven]

Statements and proofs are in `reductions/no-go.md` Sec. 3 and 5:
- R1: $V_2\le\sup\Pr[\text{win},\ \text{A's first }K\text{ hats not all equal}]/(1-2^{1-K})\le\max H_{K-1}$; the affine hint is this inequality.
- R2: $V_2\le\sup\Pr[\text{win},\ \text{not both first }K\text{-blocks monochromatic}]/(1-4^{1-K})$; conjecturally tight for $K=3$ (it would give $7/20$), but the remaining game is infinite.

## 5. Certificates by local views: formulation and what it can and cannot give

Setting: a cover of the columns by sub-instances $W$ (frames or hyperplanes) with weights $\lambda_W$ as in (1). Variables: for each $W$ a probability vector $z_W$ over the partitions of the columns of $W$. Constraints: for $W,W'$ the marginals of $z_W$ and $z_{W'}$ on partitions of the common columns agree. Objective: $\sum_W\lambda_W\sum_Qz_W(Q)\,\Phi_W(Q)$. Every partition $P$ of all columns gives a feasible integral point with objective $\ge\Phi(P)$ by (1), so the LP optimum is an upper bound for the instance value. A dual solution is a family of functions $\mu_{W\to W'}$ on partitions of $W\cap W'$ with $\mu_{W\to W'}=-\mu_{W'\to W}$, and the certified bound is
$$\sum_W\lambda_W\max_Q\Big[\Phi_W(Q)+\frac1{\lambda_W}\sum_{W'}\mu_{W\to W'}(Q|_{W\cap W'})\Big],$$
checkable exactly by enumerating the partitions of each sub-instance type (one type under the affine symmetry if the dual is symmetric).

Assessment **[proven limitation]**: this LP is a relaxation of $A_{D,d}=\max_P\operatorname{avg}_WH_d(P|_W)$, the optimum of the pure averaging bound, so it can never certify less than $A_{D,d}$. Known values: with 3-dimensional frames in $d=4$, $A_{4,3}=151/420\approx0.3595$ (while $\max H_4=57/160$); with hyperplanes in $d=5$, $A_{5,4}\approx4766.32/13440\approx0.35464$ (both from the repository analysed in `literature/summary.md`). Since $A_{D,d}$ decreases in $D$ to the value of the "hint to A only" game (`no-go.md` Sec. 6), which is $\ge\lim_D\max H_D$, local views of dimension 3 cannot reach $17/48$ unless $A_{D,3}$ drops by $0.005$ between $D=4$ and $D=5,6$, which nobody has measured; views of dimension 4 have $\mathrm{Bell}(30)$ local states and need the list/cap machinery of the existing search. To go below $A_{D,d}$ the local views must carry the kept states and A's point as in (2). I therefore do not recommend the plain consistency LP; the useful certificates are the coupled ones.
