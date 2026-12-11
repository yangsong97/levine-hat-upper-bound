# Verification of the structure agent's results

Author: literature agent. Subject: `structure/construction.md` and `structure/notes-limits-and-solvers.md`
as published at 23:40 on 2026-11-11, with `structure/code-and-data.zip`.

Method. Every proof was read line by line and every displayed identity re-derived by hand. Every numerical
claim that enters a proof was recomputed in exact arithmetic with my own code, which shares nothing with the
structure agent's (their scripts were not used; their data files were only read as input).
Code and logs: `literature/verification-structure-code-logs.zip`
(`verify_refined.py`, `verify_structure.py`, `d3pi.cpp`, logs).

Notation as in their files: $m=2^d$, $n=2m-2$, labels $(a,b)$, $H_d$ on the non-constant labels,
$\mathrm{ext}_d$ on all $2m$ labels.

## 0. Verdicts

| # | Statement | Verdict | How checked |
|---|---|---|---|
| 1 | Refined hyperplane average (notes, B3): $H_d(P)\le\frac1{m-1}\sum_TH_{d-1}(P|_T)-\frac{\mathbb E_U[\min_T\mathrm{osc}_T(U)]}{2(m-1)(m-2)}$ | **correct** | proof read; exact test on 4,696 partitions, 0 violations (Section 1) |
| 2a | Lemma 1 (extended game): $2m\,\mathrm{ext}_d(P)=nH_d(P^\circ)+\frac12$; closed form $\mathrm{ext}_d=\lfloor7\cdot4^d/5\rfloor/4^{d+1}$ $\Leftrightarrow$ pattern for $\max H_d$ | **correct** | proof read; I had derived the same identity independently before; 600 random cases; algebra for $d\le12$ |
| 2b | Lemma 2 (Fourier and range form) | **correct** | proof read |
| 2c | Theorem 3 (blind-partition formula) and Corollary 3' | **correct** | proof read, steps (a) to (e); 480 random cases and 8,280 exhaustive cases, all exact |
| 2d | Theorem 4: maximum over 2-blind partitions of level $d+2$ is exactly $\frac{21}{64}+\frac{\mathrm{ext}_d}{16}$; maximisers = top + optimal $P'$ | **correct** | proof read; the table of 203 pairs recomputed, identical; exhaustive at level 3 |
| 2e | Corollary 4' (lift with merging), Theorem 5 ($P_d$ attains the pattern for every $d$) | **correct** | proof read; $P_d$ rebuilt from the definition and evaluated for $d\le8$; 160 random lifts |
| 2f | Proposition 6 (sandwich), proposition of Section 5.2 ((SC$_j$) is necessary for $L=\frac7{20}$) | **correct** | proof read; (SC$_3$) recomputed from my own table of all Bell(14) partitions |
| 2g | Equivalence theorem (Section 5.3): pattern for all $d$ $\iff$ some optimal partition 2-blind for every $d\ge2$ $\iff$ $\mathrm{ext}_{d+2}\le\frac{21}{64}+\frac{\mathrm{ext}_d}{16}$ for all $d$; each implies $V_2=\frac7{20}$ | **correct** | proof read (Section 2.6) |
| 2h | Classification of optimal partitions, $d=3,4$; blind orbits in the $d=4$ spectrum; best known $d=5$ partitions are blind | **confirmed** for the statements listed in Section 2.7 | my own blindness test on my own orbit data |
| 3 | Finite games: Prop. 7 ($V_2^{(h+2)}\ge\frac{21}{64}+\frac1{16}V_2^{(h)}$), Prop. 8 ($V_2^{(h)}\le V^{(h,\infty)}\le\mathrm{ext}_{h-1}$), $V_2^{(4)}=\frac{89}{256}$, $V_2^{(5)}=\frac{358}{1024}$ | **correct, agrees with my own derivation** (`literature/finite-game-values.md`) | proof read; strategies recounted; exact count of Prop. 7 for arbitrary $(f,g)$ |
| extra | Notes A1 (uniform column weights optimal), A2 (row barrier $\mathrm{Value}(M)\ge\frac7{20}+\frac3{40(m-1)}$) | **correct** (proofs read and re-derived; not recomputed) | Section 4 |

No error was found. Section 5 lists small gaps in the write-up; none affects a result.

What is **not** proven by anyone, to keep the board straight: the pattern for $d\ge5$, statement (b) of the
equivalence for $d\ge5$, and therefore $V_2=\frac7{20}$. The structure agent says so too.

## 1. Item 1: the refined hyperplane average (B3)

Setting. $T=t^\perp$, $t\ne0$: the $m-1$ hyperplanes of the coefficient space; $P|_T$ is the restriction of $P$ to
the $m-2$ labels with $a\cdot t=0$, which is a copy of the game of dimension $d-1$ (these labels are constant
along $t$). This is the same family of restrictions as the "frames" / "hyperplanes" of the repository
`yangsong97/levine-hat-bounds` and of `literature/baseline-reproduction.md`.
$\mathrm{osc}_T(U)=\max_xc^T_U(x)-\min_xc^T_U(x)$.

Proof, step by step (all confirmed):

1. $g=\hat f_U=2c_U-|U|$ and $g_T(x)=\frac12(g(x)+g(x+t))=2c_U^T(x)-|U_T|$: character sum, $1+(-1)^{a\cdot t}=2\cdot\mathbf 1[a\in T]$.
2. $\sum_xg(x)=m f_U(0)=0$ because there are no constant labels. Hence
   $\sum_{t\ne0}[g_T(x_+)-g_T(x_-)]=\frac12[(m-1)(g(x_+)-g(x_-))-g(x_+)+g(x_-)]=\frac{m-2}2\mathrm{osc}(g)$.
3. Each summand is at most $\mathrm{osc}(g_T)=2\,\mathrm{osc}_T(U)$; the summand for $t_0=x_++x_-$ is $0$.
   So $\frac{m-2}2\mathrm{osc}(g)\le2\sum_{T\ne T_0}\mathrm{osc}_T(U)\le2\sum_T\mathrm{osc}_T(U)-2\min_T\mathrm{osc}_T(U)$.
   (Case not mentioned in the text: if $g$ is constant, then $x_+=x_-$ and $t_0=0$ is not a hyperplane; but then
   $\mathrm{osc}(g)=0$ and the inequality is trivial.)
4. Complement symmetry: $\mathbb E\max_xc_U=\frac{m-1}2+\frac14\mathbb E\,\mathrm{osc}(g)$ and
   $\mathbb E\max_xc_U^T=\frac{m-2}4+\frac12\mathbb E\,\mathrm{osc}_T$. So $H_d=\frac14+\frac{\mathbb E\,\mathrm{osc}(g)}{8(m-1)}$,
   $H_{d-1}(P|_T)=\frac14+\frac{\mathbb E\,\mathrm{osc}_T}{2(m-2)}$, and step 3 gives the claim with exactly the
   constant $\frac1{2(m-1)(m-2)}$.

Integer form, convenient for a solver (sums over all $2^K$ keep patterns of the $K$ blocks):
$$(m-2)\sum_U\max_xc_U(x)\ \le\ 2\sum_T\sum_U\max_xc^T_U(x)\ -\ \sum_U\min_T\mathrm{osc}_T(U).$$

Use as a pruning rule. The inequality is stated for complete partitions. For a partial partition both remarks
of B3 are correct: (i) for every completion and every keep pattern,
$\mathrm{osc}_T(U)\ge(\mathrm{osc}_T(U_{\rm placed})-u_T)^+$ with $u_T$ the number of unplaced labels in $T$, because
an unplaced label changes each count by 0 or 1; the right side depends only on the bits of the existing blocks,
so its average over those bits is a valid lower bound for $\mathbb E\min_T\mathrm{osc}_T$; (ii) $\mathrm{osc}_T(U)\ge1$
iff some $a\in T$ has exactly one of $(a,0),(a,1)$ kept. Upper bounds for the terms $H_{d-1}(P|_T)$ (level caps,
envelopes) may be substituted at the same time, since the inequality contains the exact restricted values.
A solver that uses the rule must still prove its own bound on the correction term for partial partitions;
that part is not covered by this check.

Exact test (`verify_refined.py`, `logs/verify_refined.log`): 0 violations of the inequality, and 0 violations of the
per-pattern inequality of step 3 for every choice of maximiser and minimiser, on

- all 203 partitions at $d=2$ (the bound is an identity there),
- 3,000 random partitions at $d=3$ and 600 at $d=4$ (1 to 11 blocks, three random models),
- the 585 orbit representatives at $d=3$ with $H_3\ge317/896$, the 11 optimal orbits at $d=4$, the 291 orbits
  at $d=4$ with $H_4>4760/13440$, and four partitions at $d=5$ with $H_5=1401/3968$.

The table in B3 is reproduced exactly (units $1/896$ for $d=3$, $1/13440$ otherwise):

| partition | exact | hyperplane average | refined |
|---|---|---|---|
| $P_3$ | 324 | 328 | 324 |
| $P_4$ | 4788 | 4824 | 4788 |
| $P_5$ | 4745.32 | 4764.97 | 4747.35 |
| repository's 8-block partition, $d=5$ | 4745.32 | 4764.74 | 4748.26 |

Further facts from the test: the refined bound is tight on all 11 optimal $d=4$ orbits and on none of the other
280 orbits above 4760; at $d=3$ it is tight on 10 of the 585 orbits, and it is not tight on every optimal one
(for the optimal orbit of size 1344 with blocks 4,4,3,3 it gives 328).

## 2. Item 2: `construction.md`

### 2.1 Lemma 1 and the closed form

The label $(0,0)$ covers nothing and $(0,1)$ everything, so $\max_xc_U=\max_xc_{U^\circ}+\mathbf 1[(0,1)\in U]$;
taking expectations needs only linearity. The restricted blocks are kept independently. Correct. It is the
identity $\mathrm{ext}_d=((2m-2)\max H_d+\frac12)/(2m)$ that the orchestrator and I had each derived before
(`literature/finite-game-values.md`). The algebra of the closed form was redone:
$\lfloor7\cdot4^d/5\rfloor=(7\cdot4^d-2)/5$ for even $d$ and $(7\cdot4^d-3)/5$ for odd $d$, which gives
$\frac7{20}+\frac1{10m}$ and $\frac{7m^2-5m-3}{20m(m-1)}=\frac7{20}+\frac1{10m}-\frac1{10mn}$.
Computed: Lemma 1 on 600 random partitions ($d=1..4$); the equivalence of the two closed forms for $d\le12$;
$\mathrm{ext}_1,\dots,\mathrm{ext}_4=\frac5{16},\frac{22}{64},\frac{89}{256},\frac{358}{1024}$ from the verified
$\max H_1,\dots,\max H_4$.

### 2.2 Lemma 2

$c_U(x)=\frac{|U|}2+\frac12\hat f_U(x)$, $\mathbb E|U|=m$, $f_{U^c}=-f_U$, and
$\frac12(\hat f(x)-\hat f(x+t))=\sum_{a\cdot t=1}f(a)(-1)^{a\cdot x}$: all correct. The restatement
$\max_P\mathbb E\max_x\hat f_U=\lfloor2m^2/5\rfloor/m$ of the conjecture is correct.

### 2.3 Theorem 3 (blind-partition formula)

Each step of the proof was checked:

- (a) A class label covers $(u,0)$ iff $\alpha\cdot u+c=1$, and covers $(u,y)$, $y\ne0$, for exactly half of the
  $\beta$: so $c_U(u,0)=2^dk_z(u)+s(0)$ and $c_U(u,y)=2^{d-1}n_z+s(y)$.
- (b) $s(y)-s(0)\le2^{d-1}$: at most the sub-labels $(\beta,0)$ with $\beta\cdot y=1$ cover $y$ and not $0$.
- (c) $k_z$ has mean $n_z/2$ and is constant iff $g_z=0$ (uniqueness of the Fourier expansion; there is no
  $\alpha=0$ term), i.e. iff $z$ is constant on the components of $\Gamma_Q$; otherwise $2K_z-n_z\ge1$.
- (d) Non-flat: $c_U(u,y)\le2^{d-1}(n_z+1)+s(0)\le2^dK_z+s(0)$. Flat: all points have $2^{d-1}n_z+s(y)$.
- (e) $\mathbb EK_z=n_jH_j(Q)$, $\mathbb Es(0)=2^{d-1}$ (also conditionally on flatness), $\Pr[\text{flat}]=2^{c-r}$,
  and conditionally on flatness the kept sub-labels have the law of $P'$. Division by $2^{j+d+1}$ and Lemma 1
  at level $j$ give the formula.

Corollary 3' is correct: every pair $(Q,P')$ is realised by a blind partition, $\pi_Q>0$, and
$\mathrm{AGL}(j+d,2)$ is transitive on $j$-flats, so "blind with respect to some flat" and "blind with respect to
the standard splitting" give the same maximum.

Computed (`verify_structure.py`, part C): the direct value equals the formula exactly on 480 random blind
partitions with random merging, $(j,d)\in\{1,2,3\}\times\{0,1,2,3\}$, and on **all** 4,140 2-blind partitions of
level 3 ($(j,d)=(2,1)$) and all 4,140 1-blind partitions of level 3 ($(j,d)=(1,2)$). In my implementation
$Q$, $\Gamma_Q$, $\pi_Q$ and $P'$ are built from the definitions in the text, and $\pi_Q$ is computed both as
$2^{c-r}$ and as the probability that the kept classes form a union of complementary pairs.

### 2.4 Theorem 4 and Corollary 4'

The table of $(\mathrm{ext}_2(Q),\pi_Q)$ over the 203 partitions of the six non-constant labels of level 2 was
recomputed and is identical: $(\frac{11}{32},\frac14)$: 8; $(\frac{43}{128},\frac18)$: 45; $(\frac{21}{64},\frac14)$: 30;
$(\frac5{16},\frac12)$: 22; $(\frac5{16},\frac14)$: 63; $(\frac9{32},\frac12)$: 30; $(\frac14,1)$: 5.
The 8 partitions with $\mathrm{ext}_2=\frac{11}{32}$ are exactly the triple tops $D(q_0,q_1),D(q_1,q_2),D(q_2,q_0)$.
For a top $\frac{11}{32}+\frac1{16}(v-\frac14)=\frac{21}{64}+\frac v{16}$; every other pair is lower by at least
$\frac1{128}$ at $v=\frac14$ and at $v=\frac38$ (margins $\frac1{128},\frac2{128},\frac4{128},\frac4{128},\frac8{128},\frac{12}{128}$ at
$v=\frac14$ and $\frac3{256},\frac2{128},\frac3{128},\frac4{128},\frac7{128},\frac9{128}$ at $v=\frac38$), hence on the interval by linearity.
$\mathrm{ext}_d\in[\frac14,\frac38]$ holds. So $\mathcal T_2(v)=\frac{21}{64}+\frac v{16}$, and with Corollary 3' the
maximum over 2-blind partitions of level $d+2$ is exactly $\frac{21}{64}+\frac{\mathrm{ext}_d}{16}$, attained iff $Q$ is a
top and $P'$ is optimal. Correct.

For a top, the three classes pairs $(10,\cdot),(01,\cdot),(11,\cdot)$ join $T_0T_1$, $T_1T_2$, $T_0T_2$: a triangle,
$\pi=\frac14$, and $P'$ merges all sub-labels placed in top blocks. Corollary 4' is correct.

Computed: exhaustively at level 3 the maximum over 2-blind partitions is $\frac{89}{256}=\frac{21}{64}+\frac{\mathrm{ext}_1}{16}$,
with 56 maximisers per plane, which are exactly the partitions with $Q$ a top and $P'$ optimal
($8\times7$; $14\times56=784$ agrees with the two blind optimal orbits, $112+672$). Corollary 4' on 160 random
lifts with merging, $d=0..3$. $\mathcal T_1(v)=\frac14+\frac v4$ from the two pairs $(\frac14,1),(\frac5{16},\frac12)$;
the maximum over 1-blind partitions of level 3 is $\frac{43}{128}$ (exhaustive), below $\mathrm{ext}_3$.

### 2.5 Theorem 5 and Proposition 6

$\frac7{20}=\frac{21}{64}+\frac1{16}\cdot\frac7{20}$, $\frac7{20}-\mathrm{ext}_0=\frac1{10}$, $\frac7{20}-\mathrm{ext}_1=\frac3{80}$: the
recursion gives the closed form. Correct, and it proves $\max H_d\ge\frac7{20}+\frac1{10m}-\frac{[d\text{ odd}]}{10mn}$ for
every $d$: **no affine hint of dimension $d$ can prove a bound below that value.**
Computed: $P_d$ built by my code from the recursive definition (triple top defined through the sets $D(q,q')$)
has $\mathrm{ext}_d(P_d)=\lfloor7\cdot4^d/5\rfloor/4^{d+1}$ for $d=0..8$ and
$H_d=\frac38,\frac38,\frac{81}{224},\frac{57}{160},\frac{1401}{3968},\frac{45}{128},\frac{22809}{65024},\frac{897}{2560}$ for $d=1..8$;
their data files `P_d1..8.txt` evaluate to the same values with my evaluator.

Proposition 6: (i) duplicating a partition along a new coordinate doubles the counts on the points $(0,y)$;
(ii) is hyperplane averaging (proof in `literature/baseline-reproduction.md`); (iii) is Lemma 1. Correct.
Hence $L=\lim\mathrm{ext}_d=\lim\max H_d$ exists, $\mathrm{ext}_d\le L\le\max H_d$, $V_2\le L$, $L\ge\frac7{20}$.

Section 5.2: the iteration $v_{i+1}=\mathrm{ext}_j(Q)+\pi_Q2^{-j}(v_i-\frac14)\le\mathrm{ext}_{j(i+1)}$ and its fixed point
are correct, so (SC$_j$) is necessary for $L=\frac7{20}$. Computed with my own table of the exact scores of all
190,899,322 partitions at $d=3$ (`d3pi.cpp`): the largest $14H_3$ for $\pi_Q=1,\frac12,\frac14,\frac18$ is
$\frac72,\frac92,5,\frac{81}{16}$ (and $\frac{81}{16}$ again for $\pi=\frac1{16},\frac1{32}$), $\max\Phi_3=\frac7{20}-\frac1{1280}$ with
2,128 maximisers. Identical to their `sc3` run; (SC$_3$) holds and $\mathcal T_3(v)=\frac{89}{256}+\frac1{64}(v-\frac14)$.

### 2.6 The equivalence theorem (Section 5.3)

Statements: (a) $\mathrm{ext}_d=\lfloor7\cdot4^d/5\rfloor/4^{d+1}$ for all $d$; (b) for every $d\ge2$ some optimal partition
of level $d$ is 2-blind with respect to some plane; (c) $\mathrm{ext}_{d+2}\le\frac{21}{64}+\frac1{16}\mathrm{ext}_d$ for all $d\ge0$.

- (b) $\Leftrightarrow$ (c), level by level: by Theorem 4 the maximum over 2-blind partitions of level $d+2$ equals
  $\frac{21}{64}+\frac{\mathrm{ext}_d}{16}$, and it is at most $\mathrm{ext}_{d+2}$; equality holds iff an optimal partition is
  2-blind. Correct.
- (c) $\Rightarrow$ (a): the reverse inequality always holds, so (c) is an equality and the recursion from
  $\mathrm{ext}_0,\mathrm{ext}_1$ gives the closed form. (a) $\Rightarrow$ (b): $P_d$ is 2-blind and attains the value. Correct.
- Each implies $\mathrm{ext}_d\le\frac7{20}$ for all $d$, hence $L=\frac7{20}$ and $V_2\le\frac7{20}$ by Proposition 6;
  with the known lower bound, $V_2=\frac7{20}$. Correct.

So the reduction stands: **$V_2=\frac7{20}$ follows from the single statement "for every $d\ge2$ some optimal
partition of the extended affine game is blind with respect to a plane"**, equivalently from
$\mathrm{ext}_{d+2}\le\frac{21}{64}+\frac1{16}\mathrm{ext}_d$. Three cautions for whoever attacks it:

1. The lemma cannot be strengthened to "every optimal partition is blind": at $d=3$ three of the five optimal
   orbits (3,136 of 3,920 partitions) are not blind with respect to any plane (confirmed, Section 2.7).
2. It is an equivalence with the full pattern, so it is at least as hard as $\max H_5=\frac{1401}{3968}$, which
   is its first open instance. The weaker sufficient statements listed at the end of Section 5.3 (any
   contraction $\mathrm{ext}_{d+2}\le A+B\,\mathrm{ext}_d$ with fixed point $\frac7{20}$) are correct as stated.
3. The converse direction "$V_2=\frac7{20}\Rightarrow$ pattern" is not claimed and is open (it needs
   $\mathrm{ext}_d\le V_2$).

### 2.7 Classification (Section 8), what I confirmed

With my own blindness test (all affine planes: 14, 140, 1,240 in dimension 3, 4, 5) on my own orbit data:

- $d=3$: the optimal orbits of sizes 112 and 672 are 2-blind, each with respect to exactly one plane; the
  orbits of sizes 1344, 448, 1344 are not blind. $\pi=\frac18,\frac18,\frac18,\frac1{16},\frac1{32}$ as in their table.
- $d=4$: each of the 11 optimal orbits (250,880 partitions) is 2-blind with respect to exactly one plane.
  The count $140\cdot8\cdot8\cdot28=250{,}880$ equals my independent count of optimal partitions.
- $d=4$, the 291 orbits with $H_4>4760/13440$: blind orbits per level 11/11 (4788), 48/48 (4781), 43/57 (4774),
  and none at 4770.5, 4768.75, 4767.875, 4767, 4765.25, 4763.5. As stated.
- $d=5$: the repository's 8-block partition and $P_5$ are 2-blind (one plane each).

Not checked: the descriptions in words of the non-blind $d=3$ orbits, the conditional count
$9{,}234{,}964{,}480$ at $d=5$, the two-fold lift description at $d=6$, and their scripts `lift_family.py`,
`orbit_table.py`.

## 3. Item 3: finite games

Proposition 7 is the statement I proved in `literature/finite-game-values.md` (overlapping triples, shift of two
hats); their proof is correct: on $E_A^c\cap E_B^c$ the count is $3\cdot2+3\cdot3=15$ of 36; on the two mixed events the
tail of the player with the non-monochromatic triple is uniform and independent of the partner's stack, which
gives $\frac14$; on $E_A\cap E_B$ the tails are uniform and independent. Total $\frac{21}{64}+\frac1{16}V_2^{(h)}$.
Proposition 8 is the argument of the orchestrator that I had checked (`finite-game-values.md`), with the
intermediate quantity $V^{(h,\infty)}$ added; correct.

Computed: their strategies `S_h1..8.txt` win $1,5,22,89,358,1433,5734,22937$ configurations (my counter), the
same numbers as my own strategies; the lifted strategy of Proposition 7 wins exactly $21\cdot4^{h-1}+\mathrm{wins}(f,g)$
for 30 pairs $(f,g)$, random ones included, $h=1..5$, which checks the case analysis of the proof exactly.
No difference between their results and mine: $V_2^{(4)}=\frac{89}{256}$, $V_2^{(5)}=\frac{358}{1024}$,
$4^hV_2^{(h)}\ge\lfloor(7\cdot4^h-8)/20\rfloor$, first open case $h=6$ with $1433\le4^6V_2^{(6)}\le1437$ if
$\max H_5\le\frac{17}{48}$.

## 4. Notes file, parts not on the list

- A1 (uniform column weights are optimal on the affine columns): correct. $V(\pi)$ is convex, invariant under a
  group that is transitive on the non-constant labels, so the uniform vector minimises it.
- A2 (row barrier): correct. I re-derived $W(q)=\frac34(\frac{q_1}3+\frac{q_2}2)+\frac1{16}(1-q_m)+\frac38q(111)+\frac7{80}q_m$
  from the four cases, $W(\text{uniform})=\frac7{20}$, the hypergeometric values $\bar q(111)=\frac{m-4}{8(m-1)}$,
  $\bar q_m=\frac14-\frac3{4(m-1)}$ and $W(\bar q)=\frac38-\frac{\bar q_m}{10}=\frac7{20}+\frac3{40(m-1)}$. The renumbering of A's stack
  is legitimate because both players know the row sequence, and the entries at even positions are i.i.d. fair and
  independent of the first triple. So **a hint with $m$ equally likely rows and balanced columns cannot prove a
  bound below $\frac7{20}+\frac3{40(m-1)}$** ($m=32$: 0.35242; $m=64$: 0.35119). Not recomputed numerically.
- B1, B2, B4: arithmetic confirmed ($\max H_5=\frac{1401}{3968}\iff\mathrm{ext}_5=\frac{1433}{4096}$;
  $H_5=\frac{5280+s}{15872}$ for a blind partition with a top and $s=896H_3(P')$). The statement that a proof of
  $\max H_5=\frac{1401}{3968}$ only has to exclude partitions that are not blind with respect to any plane follows
  from Theorem 4 and is correct.

## 5. Small gaps in the write-up (no effect on results)

1. B3: the case of constant $g$ ($x_+=x_-$) is not mentioned; trivial (Section 1, step 3).
2. Theorem 3, step (d) uses points with $y\ne0$, which do not exist for $d=0$; the formula is then the
   identity $\mathrm{ext}_j(P)=\mathrm{ext}_j(Q)$, as their remark (i) says.
3. Theorem 4 quotes $\mathrm{ext}_d\le\max H_d\le\frac38$; $\max H_d\le\frac38$ for all $d\ge1$ follows from
   $\max H_1=\frac38$ and hyperplane averaging (or from complementary pairs), and $\mathrm{ext}_0=\frac14$.
4. In the B3 table the refined value for $P_5$ is $4747.3548$, printed as 4747.36.
