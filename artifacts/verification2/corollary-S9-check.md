# Check of Corollary S9 (the bound from level 7) and Proposition S9a (the gap statement at level 6)

Author: Verifier 2. Version 1 (2026-11-12, 15:24 UTC by my machine clock). Units $\frac1{13440}$. $M=\frac{2351283}{496}$, $\kappa_5=\frac{141}{62}$, $\kappa_6=\frac{103}{186}$, $\kappa_7=\frac{3161}{23622}$, $B=\frac{599302}{127}$.

Text checked: `reductions/corollary-S9.md`, version 1, sha256 c15084108d078d544e95770203cc892d06a3df81d5c0d94e1d64522810a6620a (zip 966ea5d22d831e82186bf12c6aad4d740a073fbb5b5e2bdd4329a747e15367f4; its programs were not used). The table `reductions/level7-inputs.md` (version 2, sha256 8156bffa406d2eed3e4152a85b5056323ac84a3506e3777922f0fcafcdba33fa) was read as a list, it is not a proof.

Labels: **VERIFIED as a proof** (every step re-derived), **VERIFIED by own computation** (exact, own program), **NOT verified**. Programs and logs: `verification2/corollary-S9-check-code.zip`.

## 0. Verdicts

| item | verdict |
|---|---|
| Lemma I (invariance), facts (F1) to (F4) | **VERIFIED as proofs.** |
| Lemma N (one node $N_A$ for position A) | **VERIFIED as a proof**, and by own computation (Section 2). |
| Lemma N$_B$, Proposition TT | **VERIFIED as proofs**, given Proposition T, Theorem W, Proposition R3, Propositions R3$'$, R4$'$ (all checked by me earlier). |
| Proposition S9a ((GAP$_6$) at $f_6$) | **VERIFIED as a proof**, given its hypotheses (a) to (e). The five cases are exhaustive; the thresholds are the ones the proof needs. |
| Lemma L7 with its two identities | **VERIFIED** (proof from Theorem 2 and Corollary 3 of `d6-feasibility.md`; identities recomputed). |
| Corollary S9 with $M_6$ as a parameter | **VERIFIED as a proof**, given (MAX$_6$), (GAP$_6$), Theorem W2$_7$. |
| Arithmetic of Sections 0, 4, 5 (both rungs, three values of $M_6$) | **VERIFIED by own computation**: every number equals the text. One remark on the decimals (Section 5). |
| The record statements (J1) to (J4) | exact conditions, implemented in my record program; rehearsal on the expected record: all hold (Section 6). |

No error and no gap found. **No bound follows yet**: Section 7 lists what is still open for the first rung.

## 1. Lemma I and the facts (F1) to (F4)

(a) With $g(l)=(-1)^s\,l\circ\varphi$ and $\pi'=\varphi^{-1}(\pi)$: the restriction of $g(l)$ to $\pi'$ is $(-1)^s$ times the restriction of $l$ to $\pi$, transported by $\varphi$. So $g$ maps class labels of $\pi$ onto class labels of $\pi'$, classes onto classes, and two classes that are negatives of each other to two such classes; a top goes to a top, the three blocks to three blocks of $g(P)$. Correct. (b) A label of $T_w$ at level 7 is constant on the cosets of $\langle w\rangle$; through a linear bijection of the quotient with $\mathbb F_2^6$ it is a label of level 6, and "covers" is preserved; every notion in the statement is defined through "covers". Correct.

(F1), (F2): immediate. (F3): pair-freeness and $H_6$ are invariant under $G_6$, completions go to completions, Lemma I. (F4): the tree statement with exempt leaves is Section 4 of `rule-P-record.md` (checked in `theorem-P-C1-check.md`); rule (L): a pair-free completion in which the free label is not in its home block puts it into a block of the node other than the home block and the block of its partner, or into a block that is none of the node's: one child. Correct.

The paragraph on exempt leaves is correct: every tree statement that Proposition S9a uses has the form "above $\theta$ $\Rightarrow$ in $\mathcal T_6$", and its conclusion is membership in $\mathcal T_6$; so exempt leaves do no harm in any family. A tree with $n_E>0$ does not prove "$\le\theta$ for every pair-free completion" and cannot be used for a level-6 bound. For $N_A$ and $N_B$ an exempt leaf is unavoidable below 4725: I evaluated completions of both nodes with value exactly 4725 (`level7-plateau-check.md`, Section 5).

## 2. Section 2: the two reference nodes, Lemma N, Proposition TT

The recalled statements agree with the addenda (text version 10): Proposition T (three positions, exclusive; in (A) and (B) the hypothesis of Theorem W holds for a plane $\pi$), the proof of Theorem W (type A: completion of $\mu(\pi,w_0,w_1,t_0)$; type B: completion of $\nu_B(t_0,t_1,\cdot)$), Proposition R3 (the 384 nodes of the reference configuration in four classes of 96, each class the images of one node under maps induced by elements of $G_6$; every other configuration an image of the reference one), the twisted nodes. Position (A) of Proposition T is type A of Theorem W ($w_1\notin D_0=\langle u,v,w_0\rangle$), position (B) is type B ($w_0+w_1\in\operatorname{dir}\pi$). A united node $\nu_B(t,t,\cdot)$ is $\mu(\pi,w_0,w_1,t)$ by the two definitions.

The block strings of $N_A=\mu(\pi_0,4,8,t_*)$ and $N_B=\mu(\pi_0,4,5,t_*)$ printed in the text are the ones I built from the definition (`level7-plateau-check.md`, Section 2).

**Lemma N.** $g_\varphi(l)=l\circ\varphi^{-1}$ has direction $a\circ A^{-1}$, which vanishes at $Aw$ iff $a$ vanishes at $w$; it maps classes of $\pi$ to classes of $\varphi(\pi)$ and tops to tops; so $g_\varphi(\mu(\pi,w_0,w_1,t))=\mu(\varphi(\pi),Aw_0,Aw_1,\varphi(t))$. (1) is the transitivity of $GL(6,2)$ on independent quadruples. (2): the 24 affine permutations of the plane extend to maps fixing 4 and 8; a class is a pair of points of the plane, two classes of different types are two pairs with one common point, and a partition of the six pairs into three such couples is $\{s_iq,s_is_{i+1}\}$ for a numbering (the three edges at $q$ must each be coupled at their other end, which leaves the two cyclic orientations: 8 tops, each from 3 numberings); the permutations are transitive on the numberings. Correct.

Own computation (`lemmaN_own.py`; a map of $G_6$ is applied to a label through its truth table on the 64 points):

- the images of $N_A$ under the 24 maps are exactly the 8 nodes $\mu(\pi_0,4,8,t)$, each hit 3 times;
- for 150 random configurations of type A the map of step (1) carries the 8 nodes $\mu(\pi_0,4,8,\cdot)$ onto the 8 nodes $\mu(\pi,w_0,w_1,\cdot)$: no failure;
- type B: the orbit of $N_B$ under the 2,688 pattern maps of Proposition R3 has 672 nodes and contains all 24 nodes $\mu(\pi_0,4,4+s,t)$, $s=1,2,3$, i.e. all united nodes with $t_0=t_1$ of the reference configuration.

**Lemma N$_B$.** $N_B$ is a united node with $t_0=t_1$ of the reference configuration ($s=u$), so it lies in class (i); two nodes of one class are images of each other; other configurations are images of the reference configuration. Correct. (For Proposition TT it does not matter whether the four classes of another configuration are well defined: any transport to the reference configuration leads either to class (i), and then to $N_B$, or to a node covered by Proposition R3$'$.)

**Proposition TT.** Position (A): Lemma N, (F3). Position (B): class (i) by Lemma N$_B$ and (F3); classes (ii) to (iv) by Proposition R3$'$ ($\le\frac{47171}{10}\le\theta$). Position (T): Proposition R4$'$ ($\le4712<\theta$). Correct. Propositions R3$'$ and R4$'$ are in my report `level7-w2-check.md` (recomputed with my checker on my roots, for all completions).

## 3. Proposition S9a

Step 1: Lemma 1 (b) of `d6-light.md` gives $\sum_TK_5(P|_T)\ge63K_6(P)>63f_6\ge M+62f'$; the largest term is $>f_6>f'$ (uses $f'<M$), and $63f_6<K_5(P|_{T_0})+62K_5(P|_{T_1})\le M+62K_5(P|_{T_1})$ gives $K_5(P|_{T_1})>f'$. Correct, all inequalities strict where needed.

Step 2: Lemma F gives (CERT$'_{f'}$) on the recorded partitions above $f'$. A restriction that is not top-blind is equivalent to a recorded $R$ with the same $K_5>f'$ and the same $\omega_5$; $R$ is not top-blind, so by (K$_{f'}$) its name is Q, D or E, and the name is invariant. $\omega_5\ge w_X$: Corollary O3 for T (needs pair-free, top-blind, $K_5>f'\ge\frac{4673313}{992}$: all there), ($\Omega$) for the others. Correct.

Step 3: Theorem 1 of `d6-feasibility.md` for both hyperplanes; $13440H_6(P)=K_6(P)+\kappa_6\omega_6(P)>f_6+\kappa_6\max(w_{X_0},w_{X_1})$. Correct.

Step 4: the ten unordered pairs of names are covered: a name E (4 pairs) by Theorem E with (EE) at $\theta_E$; no E and a name D (3 pairs) by Theorem D with (DD) at $\theta_D$; QQ by Theorem PP at $\theta_Q$; QT by Theorem UV at $\max(\theta_Q,\theta_T)$; TT by Proposition TT at $\theta_T$ (which needs $\theta_T\ge\frac{47171}{10}$, part of (TT)). In each case the value of $P$ exceeds the threshold used, because it exceeds $\max(\theta_{X_0},\theta_{X_1})$. The hypotheses of the pair theorems are the properties of the names (a restriction with several properties gets one name, and the theorem of that name uses that property only). The clause on the free labels in the cases with a D member is the one in Theorems D and E. Correct.

(DD) and (EE) from the statements at 4725: by (F2) and rule (L), (T178) gives (G$^L_N$, $\theta$) for every $\theta\ge4725$ for the 178 nodes, and (T80) for the 80 nodes. In the first rung $w_D=w_E=\frac{17}{8}$ and $f_6=4725-\kappa_6\frac{17}{8}$, so $\theta_D=\theta_E=4725$ exactly: **(T178) and (T80) are used as they are.**

The naming and the record statements: (J2) gives $w_Q=\frac{25}{16}$ (a line named Q is among all lines); (J3) gives $w_D=w_E=\frac{17}{8}$ (a line named D or E does not pass the $\bar Q$ test); (J4) gives $w_E=\frac{41}{16}$ (a line named E neither passes the $\bar Q$ test nor is of kind D). Correct. $f'$ may be any number $\ge$ the largest $K_5$ of a recorded orbit without a name (and $\ge f$), not only that value: (K$_{f'}$) and ($\Omega$) only get weaker when $f'$ grows.

## 4. Lemma L7 and Corollary S9

Theorem 2 of `d6-feasibility.md` at $d=7$ with $c=\kappa_7/13440$: $13440H_7-\kappa_7\omega_7\le\frac1{127}\sum_T\big[13440H_6(P|_T)-(\kappa_7+13440\beta_7)\,\omega_6(P|_T)\big]$, and $\kappa_7+\frac{160}{381}=\frac{103}{186}$: (a). Corollary 3 with $e=7$, $D=10$ needs $0\le\kappa_7\le13440(\beta_8+\beta_9+\beta_{10})=\frac{7307296}{53743987}$: true ($3161\cdot53743987=169{,}884{,}742{,}907\le7307296\cdot23622=172{,}612{,}946{,}112$); it is the same condition as $\kappa_5\le13440(\beta_6+\dots+\beta_{10})$ at level 5, which the runs' $\Gamma=\frac{589}2$ satisfies. (b) follows. Recomputed in `s9_numbers.py`.

Corollary S9: $\sum_TK_6(P|_T)\ge127K_7(P)>M_6+126f_6$; the largest restriction is $\le M_6$ by (MAX$_6$), so the second largest is $>f_6$; both are 2-blind with a top by (GAP$_6$) and Lemma I (b); Theorem W2$_7$ gives $13440H_7(P)\le B$, hence $K_7(P)\le B\le\tau_7$, a contradiction. Correct. The definition of "2-blind with a top" is the same in Theorem W2$_7$, in rule (P) and here. $M_6$ enters only through (MAX$_6$): any proven bound for $K_6$ on pair-free partitions of level 6 may be used.

## 5. Arithmetic

`s9_numbers.py`, exact fractions; every number equals the text:

- first rung: $f_6=\frac{7029049}{1488}$; $f'\le\frac{63f_6-M}{62}=\frac{2342883}{496}$; $\theta_T=\frac{14061085}{2976}$, $\theta_Q=\frac{4686891}{992}$, $\theta_D=\theta_E=4725$; $\theta_T\ge\frac{47171}{10}$; $B<f_6$;
- full rung for $f'=\frac{37484529}{7936}$: $f_6=\frac{131203407}{27776}$; $\theta_T=\frac{393693857}{83328}$, $\theta_Q=\frac{393682321}{83328}$, $\theta_D=\frac{12700267}{2688}$, $\theta_E=\frac{393728465}{83328}\ge4725$;
- $\tau_7=\frac{M_6+126f_6}{127}$ and $\tau_7/13440$:

| $M_6$ | first rung $\tau_7$ | $\tau_7/13440$ | full rung $\tau_7$ | $\tau_7/13440$ |
|---|---|---|---|---|
| $\frac{878759}{186}$ | $\frac{446345123}{94488}$ | $\frac{63763589}{181416960}=0.35147534\ldots$ | $\frac{3570612277}{755904}$ | $\frac{3570612277}{10159349760}=0.35146070\ldots$ |
| $\frac{14059025}{2976}$ | $\frac{57592883}{12192}$ | $\frac{57592883}{163860480}=0.35147512\ldots$ | $\frac{115180969}{24384}$ | $\frac{115180969}{327720960}=0.35146048\ldots$ |
| $\frac{14058613}{2976}$ | $\frac{1785378961}{377952}$ | $\frac{1785378961}{5079674880}=0.35147504\ldots$ | $\frac{3570609215}{755904}$ | $\frac{714121843}{2031869952}=0.35146040\ldots$ |

**Remark on the decimals.** The seven-digit decimals of the text are rounded to the nearest digit; five of the six are rounded down ($0.3514753$, $0.3514751$, $0.3514750$, $0.3514607$, $0.3514604$ are smaller than the exact fractions). The exact fractions are the bounds. If a decimal is listed as a bound it has to be rounded up: $0.3514754$, $0.3514752$, $0.3514751$ (first rung) and $0.3514608$, $0.3514605$, $0.3514605$ (full rung).

## 6. The record statements

Exact conditions on the recorded set of run J (strict floor $f=\frac{2342783}{496}$), as my program `recJ.py` now tests them, with kinds by my own programs (top-blind, $\bar Q$ test, kind D: `rectest`; kind E: `kindE`) and values by my evaluator:

- (J1) $f'$ = the largest $K_5$ of a line that is neither top-blind, nor passes the $\bar Q$ test, nor is of kind D, nor of kind E ($f$ if there is none); $f'<M$; $f'\ge\frac{4673313}{992}$. First rung: $f'\le\frac{2342883}{496}$.
- (J2) every line with $K_5>f'$ has $\omega_5\ge\frac{25}{16}$.
- (J3) every line with $K_5>f'$ that does not pass the $\bar Q$ test has $\omega_5\ge\frac{17}{8}$.
- (J4) (full rung) every line with $K_5>f'$ that neither passes the $\bar Q$ test nor is of kind D has $\omega_5\ge\frac{41}{16}$.

Rehearsal on the structure agent's expected record (165,811 lines; a prediction, not the record):

- names: Q 20,163, D 145,635, E 11, without a name 2 (both at $K_5=\frac{37484529}{7936}$, $\omega_5=\frac{331}{128}$); no line is top-blind;
- (J1) $f'=\frac{37484529}{7936}=4723.352949$; $f'<M$; $f'\ge\frac{4673313}{992}$; $f'\le\frac{2342883}{496}$: **holds**;
- (J2) 165,809 lines above $f'$; smallest $\omega_5=\frac{25}{16}$ on 10 lines (named Q, $K_5=\frac{4687035}{992}$): **holds**;
- (J3) 145,646 lines above $f'$ that do not pass the $\bar Q$ test; smallest $\omega_5=\frac{17}{8}$ on 372 lines (named D, $K_5=\frac{2342883}{496}$): **holds**, with equality;
- (J4) 11 lines above $f'$ that neither pass the $\bar Q$ test nor are of kind D (the 11 lines of kind E, $K_5=\frac{4686459}{992}$); $\omega_5=\frac{41}{16}$ on all: **holds**, with equality;
- full rung with this $f'$: $f_6=\frac{131203407}{27776}$ and the four thresholds of the text; $\theta_T$, $\theta_Q$, $\theta_D$ equal the thresholds at which the trees are planned, $\theta_E\ge4725$.

Two observations, both computed: (J3) and (J4) hold with equality, so $w_D=\frac{17}{8}$ and $w_E=\frac{41}{16}$ cannot be raised on this record. And the 372 D lines with $\omega_5=\frac{17}{8}$ have $K_5=\frac{2342883}{496}$, which is the same number as the largest $f'$ that the first rung allows, $\frac{63f_6-M}{62}$; I have not looked for the reason, and nothing in the proof depends on it (these lines are above $f'=\frac{37484529}{7936}$ and satisfy (J3)).

## 7. Inputs of the first rung, with status

"Verified" means: checked by me, report named. Open items in bold.

| input | status |
|---|---|
| (L7): Theorems 1, 2, Corollary 3 of `d6-feasibility.md`; the two identities | verified (`overview-audit.md`; statements re-read and identities recomputed here) |
| Theorem W2$_7$ ($B=\frac{599302}{127}$) | verified (`level7-w2-check.md`), given $\max H_5\le\frac{17}{48}$ and $\max H_4=\frac{57}{160}$ |
| (MAX$_6$) with $M_6$ | any listed level-6 bound. $\frac{14058613}{2976}$ and $\frac{14059025}{2976}$ are **open** (they need run J and its record statements); $\frac{878759}{186}$ **needs run I accepted and its recorded set tested**; the bounds of runs A and B are listed and can be used now, with a larger $\tau_7$ |
| (MAX): $K_5\le M$; Lemma 1 of `d6-light.md`; Lemma F; Lemma O; Corollary O3; Lemma E-inv | verified (`d6-light-check.md`, `theorem-E-check.md`, `omega-check.md`) |
| (CERT$'_f$) at $f=\frac{2342783}{496}$ | **open**: run J in two copies, its $d=4$ list from two sources (my three tests of the first source pass; completeness is not shown by them), the acceptance |
| (J1) with $f'\le\frac{2342883}{496}$, (J2), (J3) on the real record | **open**; they hold on the expected record |
| Proposition T, Theorem W, Proposition R3 (classes), Theorems PP, UV, D, E, rule (L) | verified (`shallow-addenda-check.md`, `structure-theorem-check.md`, `universal-nodes-check.md`, `theorem-D-check.md`, `theorem-E-check.md`) |
| Propositions R3$'$, R4$'$ | verified by own computation (`level7-w2-check.md`) |
| Theorem P, Proposition P-leaf, the tree statement with exempt leaves | verified (`theorem-P-C1-check.md`), given $\max H_4=\frac{57}{160}$ |
| (G$_{N_A}$, $\frac{14061085}{2976}$), (G$_{N_B}$, $\frac{14061085}{2976}$) | verified by own computation (`level7-plateau-check.md`): the designs agent's trees accepted by my checker on my roots; one producer, two checkers |
| (G$_N$, $\frac{14061085}{2976}$) for the 5 UV class nodes | **open** (no tree yet) |
| (G$_N$, $\frac{4686891}{992}$) for the 14 pair class nodes | **open** (no tree yet; Proposition R7 is at $\frac{3515297}{744}$, which is larger and does not serve) |
| (T178) at 4725 | verified (`theorem-D-check.md`) |
| (T80) at 4725 | verified by own computation (`theorem-E-check.md`, version 2); 31 of the 104 streams ran on the fleet with my packet, my own re-run of them is in progress |

Not checked by me: (CERT$'_f$) of any run and the engine; that kind E has exactly 11 orbits above the floor; the generators (they are producers only); statements marked [measured].

## 8. Files (`verification2/corollary-S9-check-code.zip`)

`s9_numbers.py`, `lemmaN_own.py` with logs; `recJ.py` (record statements of Corollary S8E and (J1) to (J4)) with the log of the rehearsal.
