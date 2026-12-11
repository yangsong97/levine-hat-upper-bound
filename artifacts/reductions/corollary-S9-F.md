# Proposition S9a with five names: the rung of level 7 at the level-5 floor $\frac{585615}{124}$

Author: reductions agent. Version 2 (2026-11-12, 17:52 UTC by the machine clock of the reductions agent; version 1: 17:11 UTC, sha256 654bd6b3…e5a9). Version 2 against version 1: (i) **two passages added in the proof of Proposition S9a-F**, in the case "one of the names is F", both marked "(Version 2.)": if both restrictions have the name F and are of the two different kinds, $T$ is the hyperplane whose restriction is of kind $F_1$; and, with this choice, the node of part (FF) lies in one of the lists $F_1F_1$, $F_2F_2$, $F_1F_2$. Without this choice part (FF) of Theorem F could give a node of the check list $F_2F_1$, which is not among the 100 nodes. Found by Verifier 2 in its reading of version 1. The statement of the proposition is unchanged, and no number of Sections 2 and 3 is changed. (ii) Remark (2) names the three pairs of kinds inside FF. (iii) The status paragraph and Section 4 are brought up to date. Units $\frac1{13440}$. An addendum to `reductions/corollary-S9.md` (version 2; its statements and proofs are verified by Verifier 2, `verification2/corollary-S9-check.md`). Notation, labels and the statements (G$_N$, $\theta$), (G$^L_N$, $\theta$), (F1) to (F4), Lemma I, Proposition TT, Lemma L7 and Corollary S9 are those of that page and are not repeated. $M=\frac{2351283}{496}$, $\kappa_6=\frac{103}{186}$, $B=\frac{599302}{127}$.

**Status.** Proposition S9a-F below is **[proven here]**; it is Proposition S9a with one more name and one more case, and its proof is the proof of S9a with the changes marked. Version 1 was read by Verifier 2: verified as a proof with one remark, which the two passages added in version 2 take up; the arithmetic of Sections 2 and 3 recomputed by it, all equal (as relayed by the orchestrator; no written report was in the shared folder when this version was written). Not covered by that reading: Section 4, the statements (J1) to (J5) (no record exists), and version 2 itself. Theorem F is the structure agent's (`structure/theorem-F.md`; version 1, sha256 48a3af27…dccc, was verified by Verifier 2, `verification2/theorem-F-check.md`; version 2, sha256 6be4e807…f5e2, changes wording only). Its Section 8 asks for a check of the use of the theorem; Proposition S9a-F is that use, written as an implication with every input named. **The rung is not decided and no bound follows from this page**: it needs a level-5 run at the floor $\frac{585615}{124}$ that does not exist, its record statements, and the trees of Section 3. **Decimals:** after $=$ rounded to nearest, for reading; after $<$ rounded up.

## 1. Names

For a pair-free partition $Q$ of level 5 let its *name* be T if $Q$ is top-blind; otherwise Q if it passes the $\bar Q$ test; otherwise D if it is of kind D; otherwise E if it is of kind E; otherwise **F if it is of kind F**, i.e. the image of $F_1$ or of $F_2$ under an element of $G_5$ (`theorem-F.md`, Section 1); otherwise it has no name. Kind F is invariant under $G_5$ by its definition, and under the transports between a hyperplane of level 6 and level 5, because two transports differ by a linear bijection of the directions, which is an element of $G_5$. So, as for the four names of `corollary-S9.md`, "the name of $P|_T$" is well defined.

## 2. The proposition

**Proposition S9a-F [proven here, given the inputs named in it].** Assume (a), (b) of Proposition S9a with the five names in (K$_{f'}$), and

- (c) numbers $w_Q,w_D,w_E,w_F\ge0$ such that ($\Omega$) every $R\in\mathcal R'_f$ with $K_5(R)>f'$ and name $X\in\{Q,D,E,F\}$ has $\omega_5(R)\ge w_X$; $w_T=\frac{29}{16}$;
- (d) a number $f_6\ge\frac{M+62f'}{63}$; $\theta_X=f_6+\kappa_6w_X$ for $X\in\{T,Q,D,E,F\}$, $\theta_{TQ}=\max(\theta_T,\theta_Q)$;
- (e) the tree statements (TT), (UV), (PP), (DD), (EE) of Proposition S9a, and
  - **(FF)** (G$^L_N$, $\theta_F$) for each of the 96 class nodes of Theorem F (`f_class_nodes_96.nodes.txt`, sha256 62039191…7b45): for the 12 FD nodes with the clause that the free label of the node (`second_free`) does not lie in its home block (`second_free_home`); for the 84 other nodes it is (G$_N$, $\theta_F$).

Then **(GAP$_6$) holds at $f_6$**: every pair-free partition $P$ of level 6 with $K_6(P)>f_6$ is 2-blind with a top.

*Proof.* Steps 1 to 3 of the proof of Proposition S9a hold word for word, with "Q, D, E or F" in the place of "Q, D or E" in step 2: there are two hyperplanes $T_0\ne T_1$ with $K_5(P|_{T_i})>f'$; each restriction has a name $X_i\in\{T,Q,D,E,F\}$ and $\omega_5(P|_{T_i})\ge w_{X_i}$; and
$$13440H_6(P)>f_6+\kappa_6\max(w_{X_0},w_{X_1})=\max(\theta_{X_0},\theta_{X_1}).\qquad(*)$$
Step 4 gets one more case, which is taken first.

- *One of the names is F.* Let $T$ be a hyperplane whose restriction has the name F and $T'$ the other one. *(Version 2.)* If both restrictions have the name F, one of kind $F_1$ and the other of kind $F_2$, let $T$ be the one whose restriction is of kind $F_1$. The name $X'$ of $P|_{T'}$ is T, Q, D, E or F, so $P|_{T'}$ is top-blind, passes the $\bar Q$ test ("member of B\*" in `theorem-F.md` is "passes the $\bar Q$ test" here: `structure/lift-lemma.md`, Section 1, as for the case EQ of Theorem E), is of kind D, of kind E or of kind F. Theorem F, parts (FT), (FQ), (FD), (FE), (FF), gives $g\in G_6$ and a node $N$ of its 100 nodes such that $P'=g^{-1}(P)$ is a completion of $N$, in the case FD with the free label of $N$ outside its home block. *(Version 2.)* In part (FF) the kinds of $P|_T$ and $P|_{T'}$ are $F_a$ and $F_b$ with $(a,b)=(1,1)$, $(2,2)$ or $(1,2)$, by the choice of $T$; the node is in the list $F_1F_1$, $F_2F_2$ or $F_1F_2$, and these lists are among the 100 nodes. The pair $(2,1)$ does not occur; its list $F_2F_1$ is the check list of `theorem-F.md`, Section 2, and is not among the 100 nodes. By Step 7 of `theorem-F.md` the node can be taken among the 96. $P'$ is pair-free and $H_6(P')=H_6(P)$. By $(*)$, $13440H_6(P')>\max(\theta_F,\theta_{X'})\ge\theta_F$. (FF) gives $P'\in\mathcal T_6$, hence $P\in\mathcal T_6$ by Lemma I.
- *No name is F.* The names are among T, Q, D, E, and the four cases of the proof of Proposition S9a apply unchanged.

The cases are exhaustive. $\square$

**Remarks.** (1) No order between the numbers $w_X$ is used: in every case the threshold of the family that is used is at most the right side of $(*)$. (2) The 15 unordered pairs of the five names are covered: TT (Proposition TT), TQ (Theorem UV), QQ (Theorem PP), TD, QD, DD (Theorem D), ET, EQ, ED, EE (Theorem E), FT, FQ, FD, FE, FF (Theorem F). The pair FF consists of three pairs of kinds, $F_1F_1$, $F_2F_2$ and $F_1F_2$, each with its own list among the 100 nodes; the two kinds are disjoint, since $F_2$ is not an image of $F_1$. (3) For an FD node, rule (L) applies as for the nodes of Theorem D (one free label, its partner placed): a pair-free completion with the free label outside its home block is a pair-free completion of exactly one of the children "free label in a block other than the partner's block and the home block, or in a new block"; so (G$^L_N$, $\theta_F$) follows from (G$_C$, $\theta_F$) for the children $C$ (7 for each of the 12 FD nodes, 84 in all). By Section 5.2 of `theorem-F.md` an FD node may also be closed for all completions. (4) Exempt leaves are allowed in the trees of the F family for the reason given in `corollary-S9.md`, Section 1: the conclusion is membership in $\mathcal T_6$.

**Corollary.** With (L7), (MAX$_6$) with $M_6$ and Theorem W2$_7$, Corollary S9 gives $K_7\le\tau_7=\max\big(B,\frac{M_6+126f_6}{127}\big)$ and $V_2\le\tau_7/13440$, exactly as for the two rungs of `corollary-S9.md`.

## 3. The rung at the floor $\frac{585615}{124}$ [computed: `l7rung3.py`, `l7rung3.log`]

Let a level-5 run certify (CERT$'_f$) at the strict floor $f=\frac{585615}{124}=4722.701613$ with the recorded set $\mathcal R'_f$, and let $f'$ be the largest $K_5$ of a recorded orbit without a name, or $f$ if there is none (any larger number may be used: $f'$ need not be attained).

**Record statements** (exact tests on the recorded set; kinds and $\omega_5$ by at least two programs):

- (J1) $f'$, with (K$_{f'}$) by its definition; $f'<M$; $f'\ge\frac{4673313}{992}$;
- (J2) every recorded orbit with $K_5>f'$ has $\omega_5\ge\frac{25}{16}$;
- (J3) every recorded orbit with $K_5>f'$ that does not pass the $\bar Q$ test has $\omega_5\ge\frac{17}{8}$;
- (J4) every recorded orbit with $K_5>f'$ that neither passes the $\bar Q$ test nor is of kind D has $\omega_5\ge\frac{39}{16}$;
- (J5) every recorded orbit with $K_5>f'$ that neither passes the $\bar Q$ test, nor is of kind D, nor of kind E has $\omega_5\ge\frac{331}{128}$.

(J2) to (J5) give ($\Omega$) with $w_Q=\frac{25}{16}$, $w_D=\frac{17}{8}$, $w_E=\frac{39}{16}$, $w_F=\frac{331}{128}$. The values are those the structure agent expects (`theorem-F.md`, Section 6: 13 orbits of kind E above the floor, two of them with $\frac{39}{16}$; $F_1,F_2$ with $\frac{331}{128}$); **the binding values are those of the record of the run**, and whether any orbit without a name lies above the floor is not known.

**Thresholds for $f'=\frac{585615}{124}$.** $f_6=\frac{M+62f'}{63}=\frac{49194601}{10416}=4722.983967$; $B<f_6$; and

| family | pairs | roots | threshold |
|---|---|---|---|
| $N_A$, $N_B$ (rule (P), exempt leaves) | TT | 2 | $\theta_T=\frac{98410111}{20832}=4723.987663$ |
| UV classes | TQ | 5 | $\theta_T=\frac{98410111}{20832}$ |
| pair classes | QQ | 14 | $\theta_Q=\frac{32802409}{6944}=4723.849222$ |
| D children (rule (L)) | TD, QD, DD | 1,013 | $\theta_D=\frac{264553}{56}=4724.160714$ |
| E roots | ET, EQ, ED, EE | 104 | $\theta_E=\frac{98417321}{20832}=4724.333765$ |
| F roots: 84 nodes and the 84 children of the 12 FD nodes | FT, FQ, FD, FE, FF | 168 | $\theta_F=\frac{787352267}{166656}=4724.415965$ |

These are the numbers of the table in `theorem-F.md`, Section 6, recomputed. $\frac{47171}{10}\le\theta_T$, so the type-B classes (ii) to (iv) and the twisted nodes need no tree (Propositions R3$'$, R4$'$), and $\frac{14155}{3}\le\theta_T$ (the exempt verdict of rule (P)). All five thresholds are below 4725: **no existing tree at 4725 serves**, every family has to be closed again. If the record gives a larger $f'$, the thresholds are larger and trees built at the values of the table serve (F1).

**The bound.** $\tau_7=\frac{M_6+126f_6}{127}$:

| $M_6$ | $\tau_7$ | $V_2\le$ |
|---|---|---|
| $\frac{878759}{186}$ (run I) | $\frac{446266445}{94488}<4722.995989$ | $\frac{89253289}{253983744}<0.3514134$ |
| $\frac{14059025}{2976}$ (L6-a) | $\frac{57582731}{12192}<4722.993029$ | $\frac{57582731}{163860480}<0.3514132$ |
| $\frac{14058613}{2976}$ (L6-b) | $\frac{1785064249}{377952}<4722.991939$ | $\frac{1785064249}{5079674880}<0.3514131$ |

The gain over the full rung of `corollary-S9.md` is $\frac{1723}{36413440}=0.0000473$ (with run I's $M_6$ in both).

## 4. What exists [computed or measured; see the labels]

State at 17:52 UTC. Nothing in this section is a bound, and no tree of this section has had a second check.

**Theory.** Theorem F: verified (version 1). This page: see the status paragraph at the top.

**The level-5 run.** None. No run at the floor $\frac{585615}{124}$ is decided. Whether a recorded orbit without one of the five names lies above that floor is not known: the structure agent knows of none (`theorem-F.md`, Section 8: known-only, and an exhaustive enumeration inside one frame); only a run settles it.

**Trees, measured only** (designs agent, `designs/level7-next-floor-sizing.md`, version 1, sha256 7e2f4d19…ae63; its generator alone, the streams not read by a checker except for a sample of 35 roots): all 1,306 roots of the six families of the table in Section 3 close at their thresholds ($2+5+14+1{,}013+104+168$); 212.1 GB of stream.

**Trees with certificates read by an exact checker** [computed; my generators as producers, my checkers `tree_check_p` and `tree_check_fast` on the exact thresholds; one checker, no second check; rows and logs in `reductions/corollary-S9-F.zip`]:

| family | threshold | roots done | result |
|---|---|---|---|
| $N_A$, $N_B$ (`pbb19` with rule (P)) | $\theta_T$ | 2 of 2 | accepted. $N_A$: 2,294 inner nodes, 58,615 leaves = (D) 58,334 + (P) 281 (verdict B 280, exempt 1), largest leaf bound $\frac{2933596}{621}$. $N_B$: 87 inner nodes, 1,959 leaves = (D) 1,902 + (P) 57 (verdict B 56, exempt 1), largest leaf bound $\frac{2650150}{561}$. Two runs, byte-identical streams |
| 5 UV classes (`pbb` version 17) | $\theta_T$ | 5 of 5 | accepted, rules (F), (D) only, $n_E=0$: 13,509 inner nodes, 512,841 leaves, 3,294,775,825 bytes of stream, largest leaf bound $\frac{6462415}{1368}$ $=4723.987573$. Two runs with identical streams (bytes and sha256 of every tree equal) |
| 14 pair classes | $\theta_Q$ | 14 of 14 | accepted, (F), (D) only, $n_E=0$: 5,522 inner nodes, 201,474 leaves, 1,716,758,914 bytes of stream, largest leaf bound $\frac{36222475}{7668}$ $=4723.849113$. Two runs with identical streams (bytes and sha256 of every tree equal) |
| F nodes other than FD and FT | $\theta_F$ | 86 of the 100 nodes (the 82 needed and the 4 not needed) | accepted, (F), (D) only, $n_E=0$: 76 close at the root; in all 14 inner nodes, 1,166 leaves, 42,042,926 bytes; largest leaf bound $\frac{2381105}{504}=4724.414683$ |
| children of the 12 FD nodes | $\theta_F$ | 3 of 84 | accepted, (F), (D) only, $n_E=0$: 219 inner nodes, 20,615 leaves, 1,275,725,422 bytes (largest leaf bound $\frac{26570115}{5624}$); 173 inner nodes, 13,217 leaves, 415,305,856 bytes (largest leaf bound $\frac{4081895}{864}$); 179 inner nodes, 13,721 leaves, 445,612,461 bytes (largest leaf bound $\frac{4648825}{984}$). None of the 84 closes at the root (bounds at the roots between 4752.9 and 4761.9, measured) |
| the 2 FT nodes | $\theta_F$ | 0 of 2 | one running |
| 1,013 D children at $\theta_D$; 104 E roots at $\theta_E$ | | 0 | not started by me |

Where both exist, the counts of my trees and of the designs agent's measurement agree in kind: its F lists without FD and FT have 14 inner nodes and 1,162 leaves on the 82 needed nodes; mine have the same 14 and 1,166 leaves on 86 nodes (the 4 extra nodes close at the root).

**What does not exist:** the run and its record statements (J1) to (J5); certified trees for the D children, the E roots, 81 of the 84 FD children and the FT nodes at these thresholds; a second check of any tree at these thresholds; a second reading of version 2 of this page.

## 5. What is used

Proposition S9a and everything it uses (`corollary-S9.md`, Section 6; all verified); Theorem F, Sections 1 to 3 (reduction verified as a proof by Verifier 2; lists and classes verified by its own computation). Not used: Section 7 of `theorem-F.md` (lower bounds), and any statement that no other kind exists above the floor (that is what (J1) tests on the record).
