# Corollary S9: the bound from level 7, with Proposition S9a (the gap statement at level 6)

Author: reductions agent. Version 2 (2026-11-12, 15:49 UTC by the machine clock of the reductions agent; version 1: 15:08 UTC, sha256 c1508410…620a). Units $\frac1{13440}$. $M=\frac{2351283}{496}$; $\kappa_5=\frac{141}{62}$, $\kappa_6=\frac{103}{186}$, $\kappa_7=\frac{3161}{23622}$; $K_d=13440H_d-\kappa_d\,\omega_d$ for $d=5,6,7$ ($H_d$, $\omega_d$ as in `reductions/d6-feasibility.md`, Section 1). This note carries out Section 1 of the planning note `reductions/level7-plan.md`; it is written to be checked on its own, with `reductions/d6-shallow-addenda.md` (text version 10), `reductions/corollary-S8E.md` (version 2), `reductions/level7-w2.md` (version 2) and `reductions/rule-P-record.md` (version 1) open. The table of all inputs with files, hashes and status is `reductions/level7-inputs.md`.

Labels: **[proven]** = proven here, to be checked by a second agent; **[verified]** = checked by a second agent, with the place; **[computed]** = exact computation by this agent (programs and logs: `reductions/corollary-S9.zip`); **[input]** = a statement this note uses and does not prove.

**Changes in version 2.** No statement and no proof is changed. (i) Decimals of bounds: version 1 gave the six seven-digit decimals of the bounds on $V_2$ rounded to nearest, and five of them were below the exact fraction (remark of Verifier 2; my error: a decimal that is quoted as a bound must be rounded up). They and the decimals of $\tau_7$ are now rounded up and written with $<$. (ii) Section 5: a remark that $f'$ need not be attained. (iii) The status lines (this page is verified; trees now exist). (iv) `l7nums.py` prints the rounded-up decimals; `decimals_check.py` recomputes every pair "fraction = decimal" of the text.

**Decimals.** The fractions are what is proven. A decimal after $=$ is the fraction rounded to nearest, for reading only; a decimal after $<$ is rounded up and may be quoted as a bound.

**Status.** Lemma I, the facts (F1) to (F4), Lemma N, Lemma N$_B$, Proposition TT, Proposition S9a, Lemma L7 and Corollary S9 are **[verified]**: Verifier 2, `verification2/corollary-S9-check.md` (sha256 379f6cdd…5c7e), on version 1 of this note, whose statements and proofs are unchanged here; the arithmetic of Sections 0, 4 and 5 was recomputed there. **No bound follows from this note yet**: run J is not accepted, and its record statements (J1) to (J3) are open (they hold on the expected record, which is a prediction). The trees below 4725: those of $N_A$ and $N_B$ are verified (`verification2/level7-plateau-check.md` for the designs agent's trees; the trees of a second generator, `reductions/level7-plateau-own.zip`, are accepted by Verifier 2's checker as well, by the orchestrator's message); those of the 5 UV and the 14 pair class nodes are **[computed]** by this agent at the full-rung thresholds (`reductions/level7-trees.zip`), and Verifier 2's check of them is running. (T80) is verified (`verification2/theorem-E-check.md`, version 2).

## 0. Result

**Corollary S9 (short form).** Let $M_6$ be a bound for $K_6$ on the pair-free partitions of level 6, and let $f_6$ be a number such that every pair-free partition $P$ of level 6 with $K_6(P)>f_6$ is 2-blind with a top (statement (GAP$_6$) at $f_6$). Then, with $B=\frac{599302}{127}$ (Theorem W2$_7$),
$$K_7(P)\le\tau_7=\max\Big(B,\ \frac{M_6+126f_6}{127}\Big)\ \text{ for every pair-free }P\text{ of level 7},\qquad V_2\le\frac{\tau_7}{13440}.$$

**Proposition S9a (short form).** (GAP$_6$) holds at every $f_6\ge\frac{M+62f'}{63}$ for which the class trees of level 6 are closed at the thresholds $\theta_X=f_6+\kappa_6w_X$, where $f'$ is a level-5 floor above which every recorded partition has a kind, $w_T=\frac{29}{16}$, and $w_Q,w_D,w_E$ are lower bounds for $\omega_5$ on the recorded partitions above $f'$ named $\bar Q$, D, E. A tree may contain exempt leaves, in every family.

**The two rungs** (Section 5; $w_Q=\frac{25}{16}$, $w_D=\frac{17}{8}$, $w_E=\frac{41}{16}$, as on the expected record of run J):

| | $f_6$ | new trees | $\tau_7$ and $V_2\le$, with $M_6=\frac{878759}{186}$ / $\frac{14059025}{2976}$ / $\frac{14058613}{2976}$ |
|---|---|---|---|
| first rung | $\frac{7029049}{1488}=4723.823253$ | $N_A$, $N_B$, 5 UV classes at $\frac{14061085}{2976}$; 14 pair classes at $\frac{4686891}{992}$ | $<0.3514754$ / $<0.3514752$ / $\frac{1785378961}{5079674880}<0.3514751$ |
| full rung, $f'=\frac{37484529}{7936}$ | $\frac{131203407}{27776}=4723.624964$ | the same at $\frac{393693857}{83328}$ and $\frac{393682321}{83328}$; the 1,013 D children at $\frac{12700267}{2688}$ | $<0.3514608$ / $<0.3514605$ / $\frac{714121843}{2031869952}<0.3514605$ |

## 1. Notation; partitions that are 2-blind with a top; what a tree says

Level 6: points $x\in\mathbb F_2^6$, directions $a\ne0$, labels $(a,b)$; $(a,b)$ covers $x$ iff $a\cdot x+b=1$; as a function, $(a,b)$ is $x\mapsto(-1)^{a\cdot x+b}$. $T_w=\{a\ne0:a\cdot w=0\}$ is the hyperplane with normal $w$; $P|_{T_w}$ is the restriction. $G_6$ is the group of the maps $g(a,b)=(La,\ b+u\cdot a+s)$ ($L$ linear and bijective on the directions, $u\in\mathbb F_2^6$, $s\in\mathbb F_2$; Lemma O of the addenda); as functions, $g(l)=(-1)^s\,l\circ\varphi$ with the affine bijection $\varphi(x)=L^{\mathsf T}x+u$ of the points (proof of Lemma E-inv in `corollary-S8E.md`). $H_6$, $\omega_6$, $K_6$ and pair-freeness are invariant under $G_6$ (Lemma O).

A plane $\pi=p+\langle u,v\rangle$ has 48 class directions ($(a\cdot u,a\cdot v)\ne(0,0)$) and 96 class labels. A *class* is the set of the 16 labels with a given non-constant restriction to $\pi$; there are six classes, and two classes are *of the same type* iff their restrictions are negatives of each other (the two classes $(a\cdot u,a\cdot v,\gamma)$, $\gamma=0,1$, of a type $(a\cdot u,a\cdot v)$). A *top* is a partition of the six classes into three pairs of classes of different types (8 tops).

**Definition.** A partition $P$ of the 126 labels is *2-blind with a top* if there are a plane $\pi$, a top $t$ of $\pi$ and three different blocks of $P$ such that the labels of the two classes of each pair of $t$ lie in one of the three blocks, different pairs in different blocks. (Each class in one block; two classes in the same block iff they form a pair of $t$. This is the definition of top-blindness in Section 4.9 of the addenda, one level up, and the definition of `rule-P-record.md`, Section 1.) $\mathcal T_6$ denotes the set of these partitions. The same definition is used for the partitions of the labels of a hyperplane $T_w$ of level 7, whose point space is $\mathbb F_2^7/\langle w\rangle$.

**Lemma I (invariance) [proven].** (a) $\mathcal T_6$ is invariant under $G_6$. (b) A linear bijection $\mathbb F_2^7/\langle w\rangle\to\mathbb F_2^6$ induces a bijection from the labels of $T_w$ (level 7) to the labels of level 6 under which a partition of the labels of $T_w$ is 2-blind with a top iff its image is in $\mathcal T_6$, and under which $H_6$, $\omega_6$, $K_6$ and pair-freeness correspond.
*Proof.* (a) Let $g(l)=(-1)^s\,l\circ\varphi$ and let $P$ be 2-blind with the top $t$ for $\pi$. Put $\pi'=\varphi^{-1}(\pi)$, a plane. For a label $l$, the restriction of $g(l)$ to $\pi'$ is $(-1)^s$ times the restriction of $l$ to $\pi$ transported by $\varphi$; so $g$ maps the six classes of $\pi$ onto the six classes of $\pi'$, and two classes of the same type (negatives of each other) to two classes of the same type. Hence the image of $t$ is a top of $\pi'$, and the blocks $g(X)$ of $g(P)$ contain the classes of $\pi'$ as it says. (b) A linear bijection of the point spaces carries directions to directions and preserves the relation "covers"; everything in the statement is defined through it. $\square$

**Nodes, completions, trees.** A node is a set of placed labels with a partition into blocks; a completion of $N$ is a partition $P$ of all 126 labels in which two placed labels lie in one block iff they lie in one block of $N$ (addenda, Section 4.9; `d6-light.md`, Section 4a.1). For a node $N$ and a rational $\theta$:

- **(G$_N$, $\theta$)** every pair-free completion $P$ of $N$ with $13440H_6(P)>\theta$ belongs to $\mathcal T_6$;
- **(G$^L_N$, $\theta$)**, for a node with *free labels* (the class nodes of Theorem D; the ED nodes of Theorem E): every pair-free completion $P$ of $N$ **in which no free label of $N$ lies in its home block** and with $13440H_6(P)>\theta$ belongs to $\mathcal T_6$. For a node without free labels it is (G$_N$, $\theta$).

Four facts.
- (F1) (G$_N$, $\theta$) implies (G$_N$, $\theta'$) for every $\theta'\ge\theta$; the same for (G$^L$).
- (F2) If $13440H_6(P)\le\theta_0$ for every pair-free completion of $N$ (with the clause on the free labels), then (G$^L_N$, $\theta$) holds for every $\theta\ge\theta_0$: no completion is above $\theta$. In particular (T19), (T178), (T80), which are statements at 4725, give (G$^L_N$, $\theta$) for every $\theta\ge4725$ for their nodes.
- (F3) For $g\in G_6$: (G$_N$, $\theta$) implies (G$_{g(N)}$, $\theta$). ($P$ is a pair-free completion of $g(N)$ iff $g^{-1}(P)$ is one of $N$; $H_6$ is invariant; Lemma I.)
- (F4) *Certificates.* A tree with root $N$ and rules (F), (D), (R), (S), (P) that an exact checker accepts at the threshold $\theta$ proves (G$_N$, $\theta$); if it has no exempt leaf it proves $13440H_6(P)\le\theta$ for every pair-free completion **[verified: `rule-P-record.md`, Section 4, with Proposition P-leaf; `verification2/theorem-P-C1-check.md`, version 2, Section 4]**. For a node with free labels, rule (L) (addenda, Section 4.12, verified): a pair-free completion in which no free label lies in its home block is a pair-free completion of exactly one child; so (G$^L_N$, $\theta$) holds if (G$_C$, $\theta$) holds for every child $C$.

**Exempt leaves are allowed in every family.** Every tree statement used below has the form "above $\theta$ $\Rightarrow$ in $\mathcal T_6$", and the conclusion of Proposition S9a is membership in $\mathcal T_6$. So a count $n_E>0$ of exempt leaves in a tree of any family ($N_A$, $N_B$, UV, pair, D, E) leaves the proof unchanged: a completion of an exempt leaf with all class labels of the leaf's plane at home is 2-blind with a top, which is the conclusion. What changes is only what else the tree may be used for: a tree with $n_E>0$ does not prove "$\le\theta$ for every pair-free completion", so it must not be used for a level-6 bound (Corollaries S6 to S8E need $n_E=0$). By family:

| family | exempt leaves | why |
|---|---|---|
| $N_A$, $N_B$ | necessary: at least one | both nodes place class labels only, in their home blocks; a completion with all 96 class labels at home and a residual of level 4 of value $\frac{57}{160}$ has $13440H_6=4725$ exactly (Theorem P with $L=\varnothing$; value attained: verified, and [computed] in `rule_p_test.py`, part (4)), so it lies above every $\theta<4725$ and no tree without an exempt leaf can be accepted there. In the designs agent's sizing each tree has exactly one exempt leaf |
| UV, pair classes | allowed; none expected | [measured] my generator closes $U^*$ and the pair classes 3, 4 without any exemption at 4723.16 and 4721.19: no completion above. If a certified tree nevertheless had $n_E>0$, the completions concerned would be 2-blind with a top, as (GAP$_6$) concludes |
| D children, full rung | allowed; none expected | every completion of a child has its free label away from home; rule (P) gives verdict B there for the plane of the D member. An exempt leaf for another plane would again end in $\mathcal T_6$ |
| D and E at 4725 | none: the existing trees have $n_E=0$ | (F2) |

## 2. Two top-blind members below 4725

Recalled from the addenda **[verified]**. Let $P$ be a partition of level 6 with normals $w_0\ne w_1$ such that $P|_{T_{w_0}}$ and $P|_{T_{w_1}}$ are top-blind. By Proposition T (Section 4.7) exactly one of three positions holds. In positions (A) and (B) there is a plane $\pi=p+\langle u,v\rangle$ with $w_0,w_1\notin\langle u,v\rangle$ such that both restrictions are 2-blind with tops $t_0,t_1$ for the projections of $\pi$, and by the proof of Theorem W (Section 4.4):

- position (A) ($u,v,w_0,w_1$ independent): $P$ is a completion of the node $\mu(\pi,w_0,w_1,t_0)$ of Lemma R2 (exactly the class directions of $\pi$ in $T_{w_0}\cup T_{w_1}$ placed, the label of class $\kappa$ in block $t_0(\kappa)$; 36 directions placed, 12 class directions free);
- position (B) ($w_0+w_1=s\in\langle u,v\rangle$): $P$ is a completion of one of the nodes $\nu_B(t_0,t_1,\chi)$ of Section 4.3. For a configuration $(\pi,w_0)$ these are 384 nodes in four classes (i) to (iv) (Proposition R3): within the reference configuration every node of a class is the image of every other node of the class under an element of $G_6$, and every configuration is the image of the reference configuration under an element of $G_6$ that maps the family onto the family. Class (i) contains all united nodes with $t_0=t_1$; such a node is $\mu(\pi,w_0,w_1,t_0)$ of type B (40 directions placed, 8 class directions free);
- position (T): $P$ is a completion of one of the 128 twisted nodes $\nu_T$, or of an image of one under $G_6$.

Propositions R3$'$ and R4$'$ (`level7-w2.md`, Section 5) **[verified]**: $13440H_6(R)\le\frac{47171}{10}$ for every completion $R$ of a node of class (ii), (iii) or (iv), and $13440H_6(R)\le4712$ for every completion of a twisted node; by invariance the same holds for the images under $G_6$.

**The two reference nodes.** Plane $\pi_0=\{0,1,2,3\}$ ($p=0$, $u=1$, $v=2$), $w_0=4$, and the top $t_*$ with home string `010212` in the class numbering of `rule-P-record.md` (classes 0 and 2 in the first block, 1 and 4 in the second, 3 and 5 in the third):
$$N_A=\mu(\pi_0,4,8,t_*),\qquad N_B=\mu(\pi_0,4,5,t_*)=\nu_B(t_*,t_*,\text{united})\ \text{ for }s=u .$$
Block strings (label $(a,b)$ at index $2(a-1)+b$) **[computed, `lemmaN_check.py`]**:

```
N_A  010212..010212..010212..........010212..010212..010212..........010212..010212..010212..........010212..010212..010212........
N_B  010212..01..12..010212..01..12..010212..01..12..010212..01..12..010212..01..12..010212..01..12..010212..01..12..010212..01..12
```

**Lemma N (one node for position A) [proven; also computed].** Every node $\mu(\pi,w_0,w_1,t)$ of type A is $g(N_A)$ for some $g\in G_6$.
*Proof.* Let $\varphi$ be an affine bijection of the points with linear part $A$, and $g_\varphi(l)=l\circ\varphi^{-1}$ the induced map of the labels (an element of $G_6$ with $s=0$). The direction of $g_\varphi(a,b)$ is the functional $a\circ A^{-1}$, which vanishes at $Aw$ iff $a$ vanishes at $w$: $g_\varphi$ maps $T_w$ onto $T_{Aw}$. It maps the classes of $\pi$ onto the classes of $\varphi(\pi)$ and tops to tops (as in Lemma I). Hence $g_\varphi\big(\mu(\pi,w_0,w_1,t)\big)=\mu\big(\varphi(\pi),Aw_0,Aw_1,\varphi(t)\big)$, where $\varphi(t)$ is the image top.
(1) $GL(6,2)$ is transitive on the independent quadruples and a translation moves $p$: for every configuration of type A there is $\varphi$ with $\varphi(\pi_0)=\pi$, $A4=w_0$, $A8=w_1$.
(2) The stabiliser of the reference configuration is transitive on the tops. Complete $1,2,4,8$ to a basis. For an affine permutation $\sigma(x)=Bx+c$ of $\pi_0=\langle1,2\rangle$ ($B\in GL(\langle1,2\rangle)$, $c\in\langle1,2\rangle$) let $\varphi_\sigma(x)=Ax+c$ with $A=B$ on $\langle1,2\rangle$ and $A$ the identity on the other basis vectors. Then $\varphi_\sigma(\pi_0)=\pi_0$, $A4=4$, $A8=8$, and $\varphi_\sigma$ acts on $\pi_0$ as $\sigma$. All 24 permutations of the four points of $\pi_0$ are of this form. The six classes are the six pairs of points of the plane (the pair of points that the labels of the class cover), and a top is the set of the three pairs $\{s_iq,\ s_is_{i+1}\}$, $i\in\mathbb Z/3$, for a numbering $s_0,s_1,s_2,q$ of the four points (`structure/plateau-exact.md`, step (b) of the proof of Theorem P, verified). The 24 permutations act transitively on the 24 numberings, hence on the 8 tops.
(1) and (2) together give the claim. $\square$
[computed, `lemmaN_check.py`: the images of $N_A$ under the 24 maps $g_{\varphi_\sigma}$ are exactly the 8 nodes $\mu(\pi_0,4,8,t)$, each hit by 3 maps.]

**Lemma N$_B$ [verified: Proposition R3].** Every node $\nu_B(t_0,t_1,\chi)$ of class (i), in every configuration, is $g(N_B)$ for some $g\in G_6$. ($N_B$ is a united node with $t_0=t_1$ of the reference configuration, hence in class (i).)

**Proposition TT [proven, given the statements recalled above].** Let $\theta\ge\frac{47171}{10}$ and assume (G$_{N_A}$, $\theta$) and (G$_{N_B}$, $\theta$). Let $P$ be a pair-free partition of level 6 with two different hyperplanes whose restrictions are top-blind, and $13440H_6(P)>\theta$. Then $P\in\mathcal T_6$.
*Proof.* Position (A): $P$ is a completion of $\mu(\pi,w_0,w_1,t_0)=g(N_A)$ (Lemma N); by (F3) and (G$_{N_A}$, $\theta$), $P\in\mathcal T_6$. Position (B): $P$ is a completion of a node $\nu_B$ of one of the four classes. Class (i): the node is $g(N_B)$ (Lemma N$_B$), and $P\in\mathcal T_6$ by (F3) and (G$_{N_B}$, $\theta$). Classes (ii) to (iv): $13440H_6(P)\le\frac{47171}{10}\le\theta$ by Proposition R3$'$, which contradicts the hypothesis. Position (T): $13440H_6(P)\le4712<\theta$ by Proposition R4$'$, again a contradiction. $\square$

## 3. Proposition S9a

**Names.** For a pair-free partition $Q$ of level 5 let its *name* be T if $Q$ is top-blind; otherwise Q if it passes the $\bar Q$ test; otherwise D if it is of kind D; otherwise E if it is of kind E; otherwise it has no name. The four properties are invariant under $G_5$ and under the transports between a hyperplane of level 6 and level 5 (addenda, Sections 4.11 and 4.12; Lemma E-inv), so the name is invariant, and "the name of $P|_T$" is well defined.

**Proposition S9a [proven, given the inputs named in it].** Assume

- (a) (MAX): $K_5(Q)\le M$ for every pair-free $Q$ of level 5; and (CERT$'_f$) with a set $\mathcal R'_f$: every pair-free $Q$ of level 5 with $K_5(Q)>f$ is top-blind or $G_5$-equivalent to an element of $\mathcal R'_f$;
- (b) a number $f'$ with $f\le f'<M$ and $f'\ge\frac{4673313}{992}$ such that (K$_{f'}$) every $R\in\mathcal R'_f$ with $K_5(R)>f'$ has a name;
- (c) numbers $w_Q,w_D,w_E\ge0$ such that ($\Omega$) every $R\in\mathcal R'_f$ with $K_5(R)>f'$ and name $X\in\{Q,D,E\}$ has $\omega_5(R)\ge w_X$; put $w_T=\frac{29}{16}$;
- (d) a number $f_6\ge\frac{M+62f'}{63}$; put $\theta_X=f_6+\kappa_6w_X$ for $X\in\{T,Q,D,E\}$ and $\theta_{TQ}=\max(\theta_T,\theta_Q)$;
- (e) the tree statements
  - (TT) $\theta_T\ge\frac{47171}{10}$, (G$_{N_A}$, $\theta_T$) and (G$_{N_B}$, $\theta_T$);
  - (UV) (G$_N$, $\theta_{TQ}$) for each of the 5 UV class nodes of Theorem UV;
  - (PP) (G$_N$, $\theta_Q$) for each of the 14 pair class nodes of Theorem PP;
  - (DD) (G$^L_N$, $\theta_D$) for each of the 178 class nodes of Theorem D;
  - (EE) (G$^L_N$, $\theta_E$) for each of the 80 class nodes of Theorem E.

Then **(GAP$_6$) holds at $f_6$**: every pair-free partition $P$ of level 6 with $K_6(P)>f_6$ is 2-blind with a top.

By (F2), (DD) follows from (T178) if $\theta_D\ge4725$, and (EE) follows from (T80) if $\theta_E\ge4725$.

*Proof.* Let $P$ be pair-free of level 6 with $K_6(P)>f_6$.

1. *Two hyperplanes above $f'$.* By Lemma 1 (b) of `d6-light.md`, $\sum_TK_5(P|_T)\ge63K_6(P)>63f_6\ge M+62f'$ (63 hyperplanes). Let $T_0$ have the largest value and $T_1\ne T_0$ the largest among the other 62. Then $K_5(P|_{T_0})>f_6\ge\frac{M+62f'}{63}>f'$ (as $f'<M$), and $63f_6<K_5(P|_{T_0})+62K_5(P|_{T_1})\le M+62K_5(P|_{T_1})$ by (MAX), so $K_5(P|_{T_1})>\frac{63f_6-M}{62}\ge f'$. The restrictions $Q_i=P|_{T_i}$ are pair-free.
2. *Names and $\omega_5$.* By Lemma F of `corollary-S8E.md`, (CERT$'_{f'}$) holds with $\mathcal R'_{f'}=\{R\in\mathcal R'_f:K_5(R)>f'\}$. So each $Q_i$ (read through a transport) is top-blind, or it is not top-blind and is $G_5$-equivalent to some $R_i\in\mathcal R'_f$ with $K_5(R_i)=K_5(Q_i)>f'$ and $\omega_5(R_i)=\omega_5(Q_i)$ (Lemma O); then $Q_i$ has the name of $R_i$, which is Q, D or E by (K$_{f'}$) and because $R_i$ is not top-blind. Let $X_i$ be the name of $Q_i$. Then $\omega_5(Q_i)\ge w_{X_i}$: for $X_i=$ T by Corollary O3 of `structure/omega-lower-bound.md` ($Q_i$ is pair-free and top-blind with $K_5(Q_i)>f'\ge\frac{4673313}{992}$), for the other names by ($\Omega$).
3. *The value.* By Theorem 1 of `d6-feasibility.md`, applied to both hyperplanes, $\omega_6(P)\ge\max\big(\omega_5(Q_0),\omega_5(Q_1)\big)\ge\max(w_{X_0},w_{X_1})$. Hence
$$13440H_6(P)=K_6(P)+\kappa_6\,\omega_6(P)>f_6+\kappa_6\max(w_{X_0},w_{X_1})=\max(\theta_{X_0},\theta_{X_1}).$$
4. *Cases.* In each case the pair theorem gives $g\in G_6$ and a node $N$ such that $P'=g^{-1}(P)$ is a completion of $N$; $P'$ is pair-free and $H_6(P')=H_6(P)$; the tree statement gives $P'\in\mathcal T_6$, and then $P\in\mathcal T_6$ by Lemma I.
   - One of the names is E. Theorem E with the E member on $T$ and the other member, whose name is T, Q, D or E, on $T'$ (cases ET, EQ, ED, EE): $N$ is one of the 80 nodes, and in the case ED the free label of the D member is not in its home block. $13440H_6(P')>\theta_E$; (EE).
   - No name is E and one is D. Theorem D with the D member on $T$ and the other member (T, Q or D) on $T'$: $N$ is one of the 178 nodes and no free label of $N$ lies in its home block in $P'$. $13440H_6(P')>\theta_D$; (DD).
   - The names are Q and Q. Theorem PP: $N$ is one of the 14 pair class nodes. $13440H_6(P')>\theta_Q$; (PP).
   - The names are Q and T. Theorem UV (the $\bar Q$ member on $T$, the top-blind one on $T'$): $N$ is one of the 5 UV class nodes. $13440H_6(P')>\max(\theta_Q,\theta_T)=\theta_{TQ}$; (UV).
   - The names are T and T. $13440H_6(P)>\theta_T$; Proposition TT with (TT) gives $P\in\mathcal T_6$ directly.

The cases are exhaustive, and in each of them $P\in\mathcal T_6$. $\square$

**Remarks.** (1) A restriction that has several of the four properties gets one name; the theorem of its name uses only the property of the name, and the bound on $\omega_5$ is the one of the name. (2) Where the trees have no exempt leaf the case is in fact impossible (a contradiction with $13440H_6(P')\le\theta$); the proof does not need to know this. (3) Pair-freeness of $P$ is used in step 1 (Lemma 1 (b)), for the trees (pair-free completions) and for Corollary O3. (4) No statement about the level-6 value of the partitions in $\mathcal T_6$ is used or needed here; they are not bounded below 4725 at level 6.

## 4. Lemma L7 and Corollary S9

**Lemma L7 [proven: Theorem 2 and Corollary 3 of `d6-feasibility.md` (verified for all levels), with two identities computed here].** (a) For every partition $P$ of level 7: $K_7(P)\le\frac1{127}\sum_TK_6(P|_T)$ (127 hyperplanes). (b) $13440\max_PH_{10}(P)\le\max\{K_7(Q):Q$ pair-free of level 7$\}$, and $V_2\le\max_PH_{10}(P)$.
*Proof.* In units, $13440\beta_j=\frac{6720}{(2^j-1)(2^j-2)}$: $13440\beta_7=\frac{6720}{127\cdot126}=\frac{160}{381}$, $13440\beta_8=\frac{6720}{255\cdot254}=\frac{224}{2159}$, $13440\beta_9=\frac{6720}{511\cdot510}=\frac{32}{1241}$, $13440\beta_{10}=\frac{6720}{1023\cdot1022}=\frac{160}{24893}$.
(a) Theorem 2 with $d=7$ and $c=\frac{\kappa_7}{13440}\ge0$: $H_7(P)-c\,\omega_7(P)\le\frac1{127}\sum_T\big[H_6(P|_T)-(c+\beta_7)\,\omega_6(P|_T)\big]$, and
$$\kappa_7+13440\beta_7=\frac{3161}{23622}+\frac{160}{381}=\frac{3161+160\cdot62}{23622}=\frac{13081}{23622}=\frac{103\cdot127}{186\cdot127}=\frac{103}{186}=\kappa_6 .$$
(b) Corollary 3 with $e=7$, $D=10$ and $c=\frac{\kappa_7}{13440}$, which is admissible because
$$13440(\beta_8+\beta_9+\beta_{10})=\frac{224}{2159}+\frac{32}{1241}+\frac{160}{24893}=\frac{7307296}{53743987}=0.1359649\ \ge\ \kappa_7=\frac{3161}{23622}=0.1338159$$
(in integers: $3161\cdot53743987=169{,}884{,}742{,}907\le7307296\cdot23622=172{,}612{,}946{,}112$). $V_2\le\max H_{10}$ is the hint lemma (`d6-feasibility.md`, Section 1). $\square$
[computed, `l7nums.py`: the four values of $13440\beta_j$, both identities, and $\kappa_5-13440\beta_6=\kappa_6$, which is the relation between $K_5$ and $K_6$ used at level 6.]

**Corollary S9 [proven, given Lemma L7, Theorem W2$_7$ and the two hypotheses named].** Let $M_6$ and $f_6$ be numbers such that

- (MAX$_6$) $K_6(R)\le M_6$ for every pair-free partition $R$ of level 6;
- (GAP$_6$) at $f_6$: every pair-free partition $R$ of level 6 with $K_6(R)>f_6$ is 2-blind with a top.

Let $B=\frac{599302}{127}$ and $\tau_7=\max\big(B,\frac{M_6+126f_6}{127}\big)$. Then $K_7(P)\le\tau_7$ for every pair-free partition $P$ of level 7, and $V_2\le\tau_7/13440$.

*Proof.* Let $P$ be pair-free of level 7 with $K_7(P)>\tau_7$. By Lemma L7 (a), $\sum_TK_6(P|_T)\ge127K_7(P)>127\tau_7\ge M_6+126f_6$. The restrictions are pair-free; read through linear bijections of the point spaces they are pair-free partitions of level 6 with the same $K_6$ (Lemma I (b)). Let $T_0$ have the largest value and $T_1\ne T_0$ the largest among the other 126: $M_6+126f_6<K_6(P|_{T_0})+126K_6(P|_{T_1})\le M_6+126K_6(P|_{T_1})$ by (MAX$_6$), so $K_6(P|_{T_0})\ge K_6(P|_{T_1})>f_6$. By (GAP$_6$) and Lemma I (b) both restrictions are 2-blind with a top for planes of their point spaces. Theorem W2$_7$ (`level7-w2.md`, verified) gives $13440H_7(P)\le B$, so $K_7(P)\le13440H_7(P)\le B\le\tau_7$ ($\kappa_7>0$, $\omega_7\ge0$): a contradiction. The bound on $V_2$ is Lemma L7 (b). $\square$

Theorem W2$_7$ rests on $\max H_5\le\frac{17}{48}$ and $\max H_4=\frac{57}{160}$ (both listed); $M_6$ is a parameter: any listed level-6 bound may be used.

## 5. The two rungs

Run J certifies (CERT$'_f$) at the strict floor $f=\frac{2342783}{496}$ with the set $\mathcal R'_f$ of its recorded orbits. Let **$f'$** be the largest $K_5$ of a recorded orbit without a name (or $f$ if there is none). All numbers in this section **[computed, `l7nums.py`]**.

*Remark (Verifier 2).* Nothing below uses that $f'$ is attained. Proposition S9a uses of $f'$ only (K$_{f'}$), i.e. that every recorded orbit with $K_5>f'$ has a name, together with $f\le f'<M$ and the statements ($\Omega$) above $f'$. So any number $f'$ that is at least the largest $K_5$ of a recorded orbit without a name (and at least $f$) may be used in the place of that value, with (J1) to (J4) tested for it; a larger $f'$ gives a larger $f_6$, larger thresholds and a weaker bound.

**Record statements** (exact tests on the recorded set; kinds and $\omega_5$ by at least two programs):

- (J1) $f'$, and with it (K$_{f'}$) by its definition; $f'<M$, $f'\ge\frac{4673313}{992}=4711.001$;
- (J2) every recorded orbit with $K_5>f'$ has $\omega_5\ge\frac{25}{16}$;
- (J3) every recorded orbit with $K_5>f'$ that does not pass the $\bar Q$ test has $\omega_5\ge\frac{17}{8}$;
- (J4) (full rung only) every recorded orbit with $K_5>f'$ that neither passes the $\bar Q$ test nor is of kind D has $\omega_5\ge\frac{41}{16}$.

(J2) gives ($\Omega$) for the name Q with $w_Q=\frac{25}{16}$; (J3) for the names D and E with $w_D=\frac{17}{8}$ (an orbit named D or E does not pass the $\bar Q$ test); (J4) for the name E with $w_E=\frac{41}{16}$. On the structure agent's expected record (`structure/expected-runJ.zip`: 165,811 orbits, $\bar Q$ 20,163 with smallest $\omega_5=\frac{25}{16}$, D 145,635 with $\frac{17}{8}$, E 11 with $\frac{41}{16}$, two orbits without a kind at $K_5=\frac{37484529}{7936}$) all four hold with $f'=\frac{37484529}{7936}=4723.352949$.

**First rung.** $w_Q=\frac{25}{16}$, $w_D=w_E=\frac{17}{8}$, and
$$f_6=4725-\kappa_6\cdot\tfrac{17}{8}=\frac{7029049}{1488}=4723.823253 .$$
Hypothesis (d) of Proposition S9a is $f'\le\frac{63f_6-M}{62}=\frac{2342883}{496}=4723.554435$. Thresholds: $\theta_T=\theta_{TQ}=\frac{14061085}{2976}=4724.826949$, $\theta_Q=\frac{4686891}{992}=4724.688508$, $\theta_D=\theta_E=4725$. So the first rung needs:

| input | statement |
|---|---|
| record of run J | (J1) with $f'\le\frac{2342883}{496}$, (J2), (J3) |
| trees with rule (P) | (G$_{N_A}$, $\frac{14061085}{2976}$), (G$_{N_B}$, $\frac{14061085}{2976}$) |
| trees | (G$_N$, $\frac{14061085}{2976}$) for the 5 UV class nodes; (G$_N$, $\frac{4686891}{992}$) for the 14 pair class nodes |
| existing | (T178) and (T80) at 4725 (they give (DD), (EE) by (F2)); Propositions R3$'$, R4$'$ ($\frac{47171}{10}\le\theta_T$) |
| level 7 | Theorem W2$_7$; (MAX$_6$) with a listed $M_6$ |

and gives (GAP$_6$) at $\frac{7029049}{1488}$ and, since $B<f_6$,
$$\tau_7=\frac{M_6+126\cdot\frac{7029049}{1488}}{127} .$$

**Full rung.** $w_Q=\frac{25}{16}$, $w_D=\frac{17}{8}$, $w_E=\frac{41}{16}$ and $f_6=\frac{M+62f'}{63}$. For $f'=\frac{37484529}{7936}$: $f_6=\frac{131203407}{27776}=4723.624964$, $\theta_T=\theta_{TQ}=\frac{393693857}{83328}=4724.628660$, $\theta_Q=\frac{393682321}{83328}=4724.490219$, $\theta_D=\frac{12700267}{2688}=4724.801711$, $\theta_E=\frac{393728465}{83328}=4725.043983\ge4725$. It needs (J1) to (J4), the trees of the first rung at the lower thresholds $\frac{393693857}{83328}$ ($N_A$, $N_B$, UV) and $\frac{393682321}{83328}$ (pair classes), (G$_C$, $\frac{12700267}{2688}$) for the 1,013 children of the 178 nodes of Theorem D (rule (L)), and (T80) at 4725. If $f'$ comes out different, the thresholds are recomputed from it; a tree closed at a threshold $\theta$ serves every $f'$ for which the required threshold is $\ge\theta$ (F1).

| $M_6$ | first rung: $\tau_7$ | $V_2\le$ | full rung ($f'=\frac{37484529}{7936}$): $\tau_7$ | $V_2\le$ |
|---|---|---|---|---|
| $\frac{878759}{186}$ (Corollary S8 with run I) | $\frac{446345123}{94488}<4723.828667$ | $\frac{63763589}{181416960}<0.3514754$ | $\frac{3570612277}{755904}<4723.631939$ | $\frac{3570612277}{10159349760}<0.3514608$ |
| $\frac{14059025}{2976}$ (L6-a) | $\frac{57592883}{12192}<4723.825706$ | $\frac{57592883}{163860480}<0.3514752$ | $\frac{115180969}{24384}<4723.628979$ | $\frac{115180969}{327720960}<0.3514605$ |
| $\frac{14058613}{2976}$ (L6-b) | $\frac{1785378961}{377952}<4723.824616$ | $\frac{1785378961}{5079674880}<0.3514751$ | $\frac{3570609215}{755904}<4723.627888$ | $\frac{714121843}{2031869952}<0.3514605$ |

**One set of trees for both rungs.** By (F1) the trees of $N_A$, $N_B$, the UV classes and the pair classes built at the full-rung thresholds prove the first-rung statements too. More precisely, a tree with largest leaf bound $\lambda$ (over its (D) leaves, (R) leaves and (P) leaves with verdict B) is accepted at every threshold $\theta\ge\lambda$ that is also $\ge\frac{14155}{3}$ if it has an exempt leaf with free class labels; so the first-rung statement can be read off the manifest (largest leaf bound $\le\frac{14061085}{2976}$, resp. $\le\frac{4686891}{992}$) without the full-rung value of $f'$.

## 6. What is new to check, and what is used

New in this note: Lemma I; Lemma N (proof, and the computation); Proposition TT; Proposition S9a with the names and the facts (F1) to (F4); Lemma L7 (the two identities); Corollary S9; the arithmetic of Section 5.

Used, all **[verified]** unless said otherwise (files, hashes and reports: `level7-inputs.md`, part A): Lemma 1 of `d6-light.md`; Theorems 1, 2 and Corollary 3 of `d6-feasibility.md`; Lemma O, Lemma F, Lemma E-inv; Corollary O3; Proposition T, Theorem W, Proposition R3 with its classes; Propositions R3$'$, R4$'$; Theorems PP, UV, D, E; rule (L); (T19), (T178) at 4725; Theorem P, Proposition P-leaf and the tree statement with exempt leaves; Theorem W2$_7$. (T80): verified (`verification2/theorem-E-check.md`, version 2). The trees of $N_A$ and $N_B$ at $\frac{393693857}{83328}$: verified (two generators, three checkers; see Status). Not yet accepted: run J and its record statements; the trees of the 5 UV and 14 pair class nodes below 4725 ([computed], `reductions/level7-trees.zip`; Verifier 2's check is running); for the full rung also the trees of the 1,013 D children (designs agent, `designs/tests/level7-D-children.zip`, in preparation); the level-6 bounds L6-a and L6-b as (MAX$_6$) (run I's bound may be used instead, once it is listed).

Not used: any statement about the value of the partitions in $\mathcal T_6$ at level 6; rule (R) below 4725; the node $N_E$; $\max H_5=\frac{1401}{3968}$.

## 7. Files (`reductions/corollary-S9.zip`)

`l7nums.py` with `l7nums.log` (the identities of Lemma L7 and every number of Sections 0 and 5); `lemmaN_check.py` with `lemmaN_check.log` (the block strings of $N_A$, $N_B$; the 24 maps of Lemma N). The record statements (J1) to (J4) will be printed by `record_bound.py` (next version of `reductions/record-bound.zip`). Version 2 of the zip: `l7nums.py` prints the decimals of the bounds rounded up; `decimals_check.py` with `decimals_check.log` (every pair "fraction = decimal" and "fraction < decimal" of this page and of `level7-inputs.md` recomputed).
