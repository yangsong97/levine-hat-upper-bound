# Corollary S8E: Corollary S8 with a fourth kind (kind E), and what is read off the record of run J

Author: reductions agent. Version 2 (2026-11-12, 14:08 UTC by the machine clock of the reductions agent; version 1: 13:50 UTC. Version 2 changes nothing in Sections 1 to 5 except the two paragraphs marked "version 2" and adds Section 6, the second rung). Units $\frac1{13440}$. $M=\frac{2351283}{496}$, $\kappa_5=\frac{141}{62}$, $\kappa_6=\frac{103}{186}$, $K_d=13440H_d-\kappa_d\,\omega_d$. Sections 4.9 to 4.13 of `reductions/d6-shallow-addenda.md` (text version 10) are used with their notation; this note is the continuation of Section 4.13 and will become Section 4.14 there once Theorem E is checked.

Labels: **[proven]** = proven here, to be checked by a second agent; **[verified]** = checked by a second agent, with the place; **[computed]** = exact computation by this agent; **[input]** = a statement of another agent that this note uses and does not prove.

**Status.** Corollary S8E and Proposition S8E-R are **[proven]** here, **given** Theorem E (structure agent; node set computed by two enumerations, proof text `structure/theorem-E.md` announced, not yet checked) and the trees (T80) (not yet generated). No bound follows from this note until Theorem E is checked, the 80 trees are closed and checked, and run J is accepted. The targets are $V_2\le\frac{2811805}{7999488}=0.351498$ (Section 5) and, with the 14 pair classes re-closed at $\frac{3515297}{744}$ (Section 6, Proposition R7 **[computed]**, Proposition S8E-b **[proven]** here), $V_2\le\frac{14058613}{39997440}=0.351488$.

## 1. Kind E

**Definition** (structure agent, `structure/theorem-E-nodes.zip`, `README.txt`; in the words of this note). Labels of level 5 are read as functions on the points $x\in\mathbb F_2^5$: $(a,b)$ is $x\mapsto(-1)^{a\cdot x+b}$. Let $Q_4^*$ be the partition of the 30 labels of level 4 given by the string `010123020404030515150525454535` (label $(a',b')$ at index $2(a'-1)+b'$; six blocks), and $\sigma Q_4^*$ the partition with the two labels of every direction exchanged (the block of $l'$ in $\sigma Q_4^*$ is the block of $-l'$ in $Q_4^*$). A partition $Q$ of the 62 labels of level 5 is *of kind E* if there are

- an affine hyperplane $\Pi=\{x:d\cdot x=c\}$ of the point space ($d\ne0$, $c\in\mathbb F_2$),
- an affine bijection $\iota:\mathbb F_2^4\to\Pi$,
- $Q'\in\{Q_4^*,\sigma Q_4^*\}$ and an injective map $\beta$ from the six blocks of $Q'$ to the blocks of $Q$

such that for each of the 60 labels $l$ that are not constant on $\Pi$ (all labels except $(d,0)$, $(d,1)$): the block of $l$ in $Q$ is $\beta$ of the block of the level-4 label $l\circ\iota$ in $Q'$. Nothing is required of $(d,0)$ and $(d,1)$.

Two labels have the same restriction to $\Pi$ iff they are $(a,b)$ and $(a+d,b+c)$; so a partition of kind E is 4-blind for $\Pi$ and its 30 classes form an image of $Q_4^*$ under the group $G_4$ of level 4 (order $645{,}120$: linear maps, translations and the global swap; $l\circ\iota\circ\alpha$ for the affine maps $\alpha$ of $\mathbb F_2^4$ gives the first two, $\sigma$ the third). This is the wording of the structure agent's README ("an image under the level-4 group of $Q_4^*$, 161,280 images").

**The swapped form is needed [computed, two programs].** The affine stabiliser of $Q_4^*$ has order 4, and none of the $322{,}560$ affine maps of $\mathbb F_2^4$ carries $\sigma Q_4^*$ onto $Q_4^*$ (`ketest`, start-up line; `swapcheck.py`). So $161{,}280=645{,}120/4$, and a test with $Q'=Q_4^*$ only would not be invariant under the global swap, which is an element of $G_5$: on the 11 canonical representatives of the structure agent it accepts 6 and rejects 5.

**Lemma E-inv (invariance) [proven].** Kind E is invariant under $G_5$ and under the transports of a partition to a hyperplane of level 6 and back.
*Proof.* An element of $G_5$ is $g(a,b)=(La,\ b+u\cdot a+s)$ (Lemma O). As functions, $g(l)=(-1)^s\,l\circ\varphi$ with the affine bijection $\varphi(x)=L^{\mathsf T}x+u$ of the points: $a\cdot(L^{\mathsf T}x+u)+b=(La)\cdot x+b+u\cdot a$. Let $Q$ be of kind E with $(\Pi,\iota,Q',\beta)$, and put $\Pi'=\varphi^{-1}(\Pi)$, $\iota'=\varphi^{-1}\circ\iota$. For a label $m=g(l)$: $m$ is constant on $\Pi'$ iff $l$ is constant on $\Pi$, and $m\circ\iota'=(-1)^s\,l\circ\iota$. The blocks of $g(Q)$ are the images $g(B)$ of the blocks $B$ of $Q$, and the blocks of $\sigma^sQ'$ are the sets $(-1)^sB'$, $B'$ a block of $Q'$. The block of $m$ in $g(Q)$ is $g$ of the block of $l$ in $Q$, that is $g\big(\beta(B')\big)$ for the block $B'$ of $Q'$ that contains $l\circ\iota=(-1)^s\,m\circ\iota'$; and $(-1)^sB'$ is the block of $m\circ\iota'$ in $\sigma^sQ'$. So $g(Q)$ is of kind E with $(\Pi',\iota',\sigma^sQ',\beta')$, $\beta'\big((-1)^sB'\big)=g(\beta(B'))$, which is injective; $\sigma^sQ'\in\{Q_4^*,\sigma Q_4^*\}$ because $\sigma^2$ is the identity. Two readings of a restriction $P|_T$ as a partition of level 5 (maps of the form of Lemma S1$'$) differ by an element of $G_5$, so the invariance under $G_5$ covers the transports. $\square$

*(Version 2.)* The definition of `structure/theorem-E.md`, Section 1, is: (E1) the two labels of every class of $\Pi$ lie in one block, (E2) the partition induced on the 30 labels of level 4 through an affine identification is an image of $Q_4^*$ under $G_4$. This is the same property: an element of $G_4$ is an affine map followed or not by the exchange; the affine map is absorbed into $\iota$ and the exchange is the choice of $Q'$; $\beta$ is the correspondence of the six blocks. Lemma E0 (b) there is Lemma E-inv.

So "the restriction $P|_T$ of a level-6 partition is of kind E" does not depend on the reading, and a partition that is $G_5$-equivalent to one of kind E is of kind E. The structure agent confirms that its test, its two enumerations and the class maps of Theorem E use the full group $G_4$ with the exchange (orbit of $Q_4^*$: 80,640 under the affine maps, 161,280 under $G_4$); only the wording of `structure/new-kind-4724.md`, Section 2, spoke of affine identifications alone, and it has been corrected there.

**The test program [computed].** `ketest.cpp` (in `reductions/corollary-S8E.zip`; `kdtest.cpp` of Section 4.12 with the test of kind E added, written from the definition above): for each of the 62 hyperplanes it fixes one identification $\iota_0$ and runs over all $322{,}560$ affine maps and both forms. It reports top-blind / $\bar Q$ / kind D as `kdtest` does, the number of hyperplanes for kind E in the direct and in the swapped form, and the property

- (QBDE) every partition of the file is top-blind, or passes the $\bar Q$ test, or is of kind D, or is of kind E.

Results: the 11 orbits of `structure/new-kind-4724.zip`: kind E on all 11 (6 direct, 5 swapped), no other kind. The structure agent's 3,936 pair-free 4-blind lifts with $K_5>4724$: top-blind 3,508, $\bar Q$ 415, kind E 13, none 0; on every line the verdict is that of the structure agent's `kind_test` (TOP, QBAR, NONE). The 33 orbits without a kind of the probe sample at 4722 and the two orbits with $K_5=\frac{37484529}{7936}$: kind E on none (so (QBDE) fails on them, as it must).

## 2. Theorem E and the trees, in the form used

**Theorem E [input; structure agent, `structure/theorem-E-nodes.zip`; the node set is computed by two enumerations, the proof text is announced].** Let $P$ be a partition of the 126 labels of level 6 and $T\ne T'$ hyperplanes such that $P|_T$ is of kind E and $P|_{T'}$ is

- (ET) top-blind, or (EQ) passes the $\bar Q$ test, or (ED) is of kind D, or (EE) is of kind E.

Then there are $g\in G_6$ and a node $N$ from a list of 1 (ET), 13 (EQ), 6 (ED), 60 (EE) nodes (`e_class_nodes_80.nodes.txt`, 80 lines) such that $g^{-1}(P)$ is a completion of $N$; in the case (ED), a completion in which the free label of the D member (field `second_free` of the index file) does not lie in its home block (field `second_free_home`). $P$ need not be pair-free.

**(T80)** For each of the 80 nodes $N$: every pair-free completion $P$ of $N$, and for an ED node every pair-free completion in which the label `second_free` does not lie in the block `second_free_home`, has $13440H_6(P)\le4725$.

*(Version 2.) The statement of `structure/theorem-E.md`, Section 2* (version 1 of that file) is the statement above: the same four cases and node files, $P$ not assumed pair-free, the clause on the free label in (ED); "member of B\*" there is "passes the $\bar Q$ test" here (`structure/lift-lemma.md`, Section 1). *The 80 lines checked by this agent* **[computed]** (`enode_forced.cpp`, log `enode_forced_80.log`): on every line the 60 labels of the E pattern are placed in reference position on $T_{32}$ ($d=16$, $c=0$); a search over the 62 other hyperplanes and all patterns of the stated second kind (planes with tops, the same with a free class label, all $\bar Q$ systems, all point hyperplanes with both forms of $Q_4^*$) finds exactly one pair ($g$, second pattern) whose labels together with the 60 are exactly the placed labels of the line, with the $g$ of the index file; no placed pair; for the six ED lines the only half-placed direction carries the free label of the D pattern and its home block is the block of the index file; on the other lines no direction is half-placed. So each line is the node of a case and places only forced labels. (That no class is missing is the enumeration of the structure agent and its check, not this test.)

*How (T80) is certified.* ET, EQ, EE nodes: a tree with the node as root, rules (D), (F) (and (R) where it applies), accepted by the exact checker at 4725. ED nodes: rule (L) of Section 4.12 with the free label `second_free`: one child for each block of the node other than the block of its partner label and its home block, and one child "new block"; each child is a root. The node $N_E$ (the E member alone) is not used.

## 3. The corollary

**Corollary S8E (Corollary S8 with kind E) [proven, given Theorem E; the other inputs as in Corollary S8].** Let $f<M$. Assume (MAX), and (CERT$'_f$) with a set $\mathcal R'_f$ that has (QBDE); (T19) and (T178), both at 4725; Theorem E and (T80); and, for a number $\omega_*\ge0$ and the $\tau$ below,

- ($\Omega_\tau$) $\ \omega_5(Q)\ge\omega_*$ for every pair-free partition $Q$ of level 5 with $K_5(Q)>\tau$.

Then for every
$$\tau\ \ge\ \max\Big(4725-\tfrac{103}{186}\,\omega_*,\ \ \frac{M+62f}{63}\Big)$$
$K_6(P)\le\tau$ for every pair-free partition $P$ of level 6, and $V_2\le\tau/13440$.

*Proof.* Let $P$ be pair-free of level 6 with $K_6(P)>\tau$.

1. *Two hyperplanes above $f$, one of them above $\tau$* (Step 1 of Corollary S6 and the Remark of Section 4.13). By Lemma 1 (b) of `d6-light.md`, $\sum_TK_5(P|_T)\ge63K_6(P)>63\tau$. Let $T_0$ be a hyperplane with the largest value: $K_5(P|_{T_0})>\tau$, and $\tau\ge\frac{M+62f}{63}>f$ because $f<M$. Let $T_1\ne T_0$ have the largest value among the other 62: $63\tau<M+62K_5(P|_{T_1})$ by (MAX), so $K_5(P|_{T_1})>\frac{63\tau-M}{62}\ge f$. Both restrictions are pair-free.
2. *Kinds.* By (CERT$'_f$) each $P|_{T_i}$ is top-blind or the image of an element of $\mathcal R'_f$ under $G_5$ and a transport; by (QBDE) and the invariance of the four properties (Section 4.11 for top-blindness and the $\bar Q$ test, Section 4.12 for kind D, Lemma E-inv for kind E), each restriction is top-blind, or passes the $\bar Q$ test, or is of kind D, or is of kind E. Choose for each restriction one property that it has, and call it T, Q, D or E.
3. *$13440H_6(P)\le4725$ in every case.* If neither restriction is called E: this is the case analysis of Corollary S7 (T,T: Theorem W2; Q,T and Q,Q: Theorems UV, PP with (T19); D,T, Q,D and D,D: Theorem D with (T178)); none of these statements contains $\tau$. If one restriction is called E, name it $T$ and the other $T'$: Theorem E gives $g\in G_6$ and a node $N$ of the 80 with $P'=g^{-1}(P)$ a completion of $N$, in the case (ED) with the free label not in its home block. $P'$ is pair-free ($G_6$ maps the two labels of a direction to the two labels of a direction), so $13440H_6(P')\le4725$ by (T80), and $H_6(P)=H_6(P')$.
4. *The oscillation term.* By Theorem 1 of `d6-feasibility.md`, $\omega_6(P)\ge\omega_5(P|_{T_0})$, and $\omega_5(P|_{T_0})\ge\omega_*$ by ($\Omega_\tau$), since $P|_{T_0}$ is pair-free with $K_5>\tau$. Hence $K_6(P)=13440H_6(P)-\kappa_6\,\omega_6(P)\le4725-\frac{103}{186}\omega_*\le\tau$, a contradiction.

$V_2\le\tau/13440$ as in Corollary S7 (Lemma 1 (a) of `d6-light.md` with the chain of Corollary S4$'$). $\square$

**Remarks.** (1) The proof is that of Corollary S8 with one more branch in step 3; with no partition of kind E in $\mathcal R'_f$ it is Corollary S8. (2) A restriction with several of the properties does no harm: each theorem uses only its own hypothesis. In the case E, D the restriction called D satisfies (D2) for its plane by the definition of kind D, which is what the clause on the free label in Theorem E refers to. (3) (QBDE) is one-sided: a recorded partition with none of the four properties means that the corollary does not apply to that set with that floor (see Section 4 for the way out: a higher floor). (4) The trees of (T80) are at 4725, like (T19) and (T178); $\tau$ does not enter them.

## 4. Reading the bound off a record

**Lemma F (a record serves every higher floor) [proven].** If (CERT$'_f$) holds with $\mathcal R'_f$ and $f'\ge f$, then (CERT$'_{f'}$) holds with $\mathcal R'_{f'}=\{R\in\mathcal R'_f:K_5(R)>f'\}$.
*Proof.* A pair-free $Q$ with $K_5(Q)>f'\ge f$ is top-blind or $G_5$-equivalent to some $R\in\mathcal R'_f$; $K_5$ is invariant under $G_5$ ($H_5$ is, and $\omega_5$ by Lemma O), so $K_5(R)=K_5(Q)>f'$. $\square$

**Proposition S8E-R (the threshold from a record) [proven, given the inputs of Corollary S8E and Corollary O3].** Assume (MAX), (CERT$'_f$) with $\mathcal R'_f$, (T19), (T178), Theorem E, (T80). Let $f\le f'<M$ be such that

- (K$_{f'}$) every $R\in\mathcal R'_f$ with $K_5(R)>f'$ is top-blind, or passes the $\bar Q$ test, or is of kind D, or is of kind E,

and put
$$\Theta(f')=\max\Big\{\min\big(K_5(R),\ 4725-\tfrac{103}{186}\,\omega_5(R)\big)\ :\ R\in\mathcal R'_f,\ K_5(R)>f'\Big\}\ \ (-\infty\text{ if there is no such }R),\qquad\theta_T=4725-\tfrac{103}{186}\cdot\tfrac{29}{16}=\frac{14058613}{2976}=4723.996304 .$$
Then for every $\tau\ge\max\big(\frac{M+62f'}{63},\ \Theta(f'),\ \theta_T\big)$: $K_6(P)\le\tau$ for every pair-free $P$ of level 6, and $V_2\le\tau/13440$.

*Proof.* By Lemma F, (CERT$'_{f'}$) holds with $\mathcal R'_{f'}$, which has (QBDE) by (K$_{f'}$). Let $P$ be pair-free with $K_6(P)>\tau$. Steps 1 to 3 of the proof of Corollary S8E (with $f'$ in place of $f$) give $13440H_6(P)\le4725$ and a hyperplane $T_0$ with $Q=P|_{T_0}$ pair-free and $K_5(Q)>\tau>f'$. By Theorem 1 of `d6-feasibility.md`, $\omega_6(P)\ge\omega_5(Q)$, so $K_6(P)\le4725-\kappa_6\,\omega_5(Q)$. If $Q$ is top-blind, $\omega_5(Q)\ge\frac{29}{16}$ by Corollary O3 of `structure/omega-lower-bound.md` (its hypothesis $K_5(Q)>\frac{4673313}{992}=4711.001$ holds because $K_5(Q)>\tau\ge\theta_T$), and $K_6(P)\le\theta_T\le\tau$. Otherwise $Q$ is equivalent to some $R\in\mathcal R'_{f'}$ with $K_5(R)=K_5(Q)>\tau$ and $\omega_5(R)=\omega_5(Q)$ (Lemma O). As $\min\big(K_5(R),4725-\kappa_6\omega_5(R)\big)\le\Theta(f')\le\tau<K_5(R)$, the minimum is the second term: $4725-\kappa_6\omega_5(R)\le\tau$, and $K_6(P)\le4725-\kappa_6\omega_5(Q)\le\tau$. In both cases a contradiction. $\square$

(This is Corollary S8E with ($\Omega_\tau$) and $\omega_*=\frac{186}{103}(4725-\tau)$ when $\tau\le4725$; the direct proof avoids the case distinction.) The threshold $\max\big(\frac{M+62f'}{63},\Theta(f'),\theta_T\big)$ does not decrease when $f'$ is raised (a recorded partition with $K_5\le f'$ contributes at most $K_5\le f'<\frac{M+62f'}{63}$ to $\Theta$ of a lower floor), so the best choice is the smallest $f'\ge f$ with (K$_{f'}$): **$f'$ = the largest $K_5$ of a recorded partition without a kind** (or $f$ if there is none). A recorded partition with $K_5\le f'$ is not used at all, whatever its kind or its $\omega_5$.

## 5. The application to run J: what must hold for $0.351498$

Run J: engine run at $\tau_J=\frac{2342783}{496}=4723.352823$ (strict), which gives (CERT$'_f$) for $f=\tau_J$. Known partitions without a kind: two orbits with $K_5=\frac{37484529}{7936}=4723.352949$ (found by the structure agent; `ketest`: none of the four kinds; `komega_list`: this $K_5$, $\omega_5=\frac{331}{128}$).

Target: $\tau=4725-\frac{103}{186}\cdot\frac{25}{16}=\frac{14059025}{2976}=4724.134745$, $\ \frac{\tau}{13440}=\frac{2811805}{7999488}=0.351498$. The floor with $\frac{M+62f'}{63}=\tau$ is $f'_0=\frac{290536959}{61504}=4723.870951$. By Proposition S8E-R the bound holds if the record of run J satisfies the two exact statements

- **(K)** every recorded orbit with $K_5>\frac{290536959}{61504}$ is $\bar Q$, D or E (or top-blind);
- **(W)** every recorded orbit with $K_5>\frac{14059025}{2976}$ has $\omega_5\ge\frac{25}{16}$.

Indeed (K) is (K$_{f'_0}$), and (W) says $\Theta(f'_0)\le\tau$: an orbit with $K_5\le\tau$ contributes at most $K_5\le\tau$, an orbit with $K_5>\tau$ contributes $4725-\kappa_6\omega_5\le\tau$. No condition is put on recorded orbits with $K_5\le\frac{290536959}{61504}$ (kind) or $\le\frac{14059025}{2976}$ ($\omega_5$).

In general, with $f'$ = the largest $K_5$ of a recorded orbit without a kind, the bound of the record is exactly
$$\tau_{\rm rec}=\max\Big(\frac{M+62f'}{63},\ \Theta(f'),\ \frac{14058613}{2976}\Big).$$
$\Theta\ge\frac{14059025}{2976}$ is already known (10 $\bar Q$ orbits with $K_5=\frac{4687035}{992}=4724.8337$ and $\omega_5=\frac{25}{16}$), so $\tau_{\rm rec}\ge\frac{14059025}{2976}$, with equality iff (W) holds and $f'\le\frac{290536959}{61504}$. For the expected $f'=\frac{37484529}{7936}$: $\frac{M+62f'}{63}=\frac{131203407}{27776}=4723.624964$, far below. If (W) fails, $\tau_{\rm rec}=\Theta(f')$ is still a valid bound. If a partition without a kind appears above $\frac{290536959}{61504}$, the first term exceeds $\frac{14059025}{2976}$ and $\tau_{\rm rec}=\max\big(\frac{M+62f'}{63},\Theta(f')\big)$.

**What is known before the run [computed].** On the structure agent's expected set above $\frac{4686459}{992}$ (141,511 orbits; `reductions/run-checks.md`) the smallest $\omega_5$ is $\frac{25}{16}$, attained only at $K_5=\frac{4687035}{992}$: (W) holds there. In the slab $\big(\frac{14059025}{2976},\frac{4686459}{992}\big]$: the 11 E orbits ($\omega_5=\frac{41}{16}$) and, in the probe sample at 4722, $\bar Q$ orbits with $K_5=\frac{9372801}{1984}=4724.1941$ ($\omega_5\ge\frac{59}{32}$) and $\frac{18745461}{3968}=4724.1585$ ($\frac{119}{64}$). In that sample (1,924 orbits above $f'_0$: $\bar Q$ 598, D 1,326, none without a kind) $\Theta$ is below $\frac{14059025}{2976}$. Everything above $\frac{4686459}{992}$ is also in the record of run I, so the only part of (K) and (W) that needs run J is the slab $\big(\frac{290536959}{61504},\frac{4686459}{992}\big]$.

**The inputs of the bound $\frac{2811805}{7999488}$, and what is new against Corollary S8 at run I's floor.**

| | input | status / evidence | new? |
|---|---|---|---|
| 1 | (CERT$'_f$) at $f=\frac{2342783}{496}$, strict, with its $d=4$ list of floor $\le f$ | run J, two copies, the acceptance of the orchestrator | new run |
| 2 | (K): kind of every recorded orbit with $K_5>\frac{290536959}{61504}$ | kind tests with kind E by at least two programs: `kind_test` / `etest` (structure agent), `rectest` (Verifier 2, with kind E), `ketest` (this agent) | new: kind E in the tests |
| 3 | (W): exact $\omega_5$ of every recorded orbit with $K_5>\frac{14059025}{2976}$ | two programs (`komega_list` here) | as for run I |
| 4 | (MAX), $f<M$ | unchanged | no |
| 5 | Theorem W2; Theorems PP, UV with (T19); Theorem D with (T178), all at 4725 | **[verified]**, unchanged | no |
| 6 | Theorem E | **[input]**: node set computed twice by the structure agent; proof text and its check outstanding | **new** |
| 7 | (T80): the 80 nodes at 4725 (ED nodes through rule (L)) | trees by the designs agent; `tree_check_fast` (this agent) and Verifier 2's checker | **new** |
| 8 | Lemma E-inv | **[proven]** here; to be checked | **new** |
| 9 | Corollary O3 ($\omega_5\ge\frac{29}{16}$ for top-blind partitions above 4711.001), Lemma O, Theorem 1 of `d6-feasibility.md`, the Remark on ($\Omega_\tau$) | **[verified]** (`verification2/omega-check.md`) | no |
| 10 | Corollary S8E, Lemma F, Proposition S8E-R | **[proven]** here; to be checked | **new** (short) |
| 11 | the reduction to pair-free partitions and $V_2\le\max H$ | unchanged | no |

Not needed for this bound: any tree below 4725, rule (P) or an exempt leaf, the node $N_E$, Theorem W2$_7$ and the level-7 statements.

## 6. The second rung: the $\bar Q\bar Q$ classes below 4725 (L6-b)

In Proposition S8E-R the threshold cannot go below $\Theta\ge4725-\kappa_6\cdot\frac{25}{16}$, because of recorded partitions with $\omega_5=\frac{25}{16}$. Such partitions pass the $\bar Q$ test, and two of them on two hyperplanes put $P$ into a pair class of Theorem PP. If the trees of the 14 pair classes are closed a little below 4725, the threshold goes down to $\theta_T$.

- (T14$_\theta$) $\ 13440H_6(P)\le\theta$ for every pair-free completion $P$ of each of the 14 pair class nodes of Theorem PP (`pair_classes.nodes.txt`). (T14$_{4725}$) is part of (T19).

**Proposition S8E-b [proven, given the inputs of Proposition S8E-R].** Assume (MAX), (CERT$'_f$) with $\mathcal R'_f$, (T19), (T178), Theorem E, (T80), and let $f\le f'<M$, $f'\ge\frac{4673313}{992}$, be such that (K$_{f'}$) holds. Let $w_Q\ge0$ and $\theta_Q$ be numbers such that

- (Q$_{f'}$) every $R\in\mathcal R'_f$ with $K_5(R)>f'$ and $\omega_5(R)<\frac{29}{16}$ passes the $\bar Q$ test and has $\omega_5(R)\ge w_Q$;
- (T14$_{\theta_Q}$) holds.

Then for every $\tau\ge\max\big(\frac{M+62f'}{63},\ \theta_T,\ \theta_Q-\frac{103}{186}w_Q\big)$, $\theta_T=\frac{14058613}{2976}$: $K_6(P)\le\tau$ for every pair-free $P$ of level 6, and $V_2\le\tau/13440$.

*Proof.* Let $P$ be pair-free with $K_6(P)>\tau$. Steps 1 to 3 of the proof of Corollary S8E with $f'$ in place of $f$ (Lemma F, (K$_{f'}$)) give hyperplanes $T_0\ne T_1$ such that $Q_i=P|_{T_i}$ is pair-free with $K_5(Q_i)>f'$ and is top-blind or $G_5$-equivalent to some $R_i\in\mathcal R'_f$ with $K_5(R_i)>f'$, and $13440H_6(P)\le4725$. Theorem 1 of `d6-feasibility.md` holds for every hyperplane: $\omega_6(P)\ge\max\big(\omega_5(Q_0),\omega_5(Q_1)\big)$.
(a) If $\omega_5(Q_i)\ge\frac{29}{16}$ for $i=0$ or $i=1$: $K_6(P)\le4725-\kappa_6\cdot\frac{29}{16}=\theta_T\le\tau$.
(b) Otherwise both $\omega_5(Q_i)<\frac{29}{16}$. Then $Q_i$ is not top-blind (Corollary O3, as $K_5(Q_i)>f'\ge\frac{4673313}{992}$), so it is equivalent to $R_i$, with $\omega_5(R_i)=\omega_5(Q_i)<\frac{29}{16}$ (Lemma O). By (Q$_{f'}$), $R_i$ passes the $\bar Q$ test, hence so does $Q_i$ (invariance, Section 4.11), and $\omega_5(Q_i)\ge w_Q$. By Theorem PP, $P$ is a completion of $h(N)$ for some $h\in G_6$ and one of the 14 pair class nodes $N$; $h^{-1}(P)$ is a pair-free completion of $N$, so $13440H_6(P)=13440H_6(h^{-1}(P))\le\theta_Q$ by (T14$_{\theta_Q}$). Hence $K_6(P)\le\theta_Q-\kappa_6\,\omega_6(P)\le\theta_Q-\kappa_6w_Q\le\tau$.
In both cases a contradiction. $\square$

**Proposition R7 ((T14$_\theta$) at $\theta=\frac{3515297}{744}=4725-\frac{103}{744}=4724.861559$) [computed, exact].** Each of the 14 pair class nodes is the root of a tree with rules (D), (F) that the exact checker accepts at $\frac{3515297}{744}$ with the class node as root.

| class | inner nodes | leaves | largest leaf bound | | class | inner nodes | leaves | largest leaf bound |
|---|---|---|---|---|---|---|---|---|
| 0 | 175 | 4,719 | $\frac{5107575}{1081}=4724.861240$ | | 7 | 0 | 1 | $\frac{13990}{3}=4663.333333$ |
| 1 | 9 | 295 | $\frac{1686775}{357}=4724.859944$ | | 8 | 0 | 1 | $\frac{13870}{3}=4623.333333$ |
| 2 | 0 | 1 | $\frac{1820245}{387}=4703.475452$ | | 9 | 1 | 21 | $\frac{42520}{9}=4724.444444$ |
| 3 | 1,019 | 41,525 | $\frac{20283830}{4293}=4724.861402$ | | 10 | 0 | 1 | $\frac{14110}{3}=4703.333333$ |
| 4 | 3,417 | 122,185 | $\frac{9889135}{2093}=4724.861443$ | | 11 | 0 | 1 | $\frac{1203145}{258}=4663.352713$ |
| 5 | 0 | 1 | $\frac{58493935}{12384}=4723.347464$ | | 12 | 23 | 593 | $\frac{18115025}{3834}=4724.836985$ |
| 6 | 0 | 1 | $\frac{13810}{3}=4603.333333$ | | 13 | 0 | 1 | $\frac{14150}{3}=4716.666667$ |
| all 14 | 4,644 | 169,346 | $\frac{9889135}{2093}=4724.861443$ | | | | | |

Generator `pbb` (version 17, threshold 4724.8615, floating point, decides nothing); checker `tree_check_fast FILE 3515297/744 ROOT` (exact integers; it generates the children itself and recomputes every certificate; the threshold is compared as a fraction). The trees are hardly larger than at 4725: there the generator took 122,410 (class 4), 42,225 (class 3) and 4,894 (class 0) bound evaluations **[measured]**, here 125,602, 42,544 and 4,894 (inner nodes plus leaves). The leaf bounds just below the threshold are artefacts of the stopping rule of the generator. `l6b/manifest.txt`: one line per class with threshold, sizes, largest leaf bound, byte count and sha256 of the tree stream; the five trees with more than one leaf beyond the root certificate (classes 0, 1, 3, 4, 12) were generated twice with identical byte counts and sha256 (second run of the generator and of the checker). The streams of classes 3 and 4 (481 MB and 955 MB) are not kept; `l6b_close.py` regenerates all 14 in about 7 minutes. A second checker should repeat this (Verifier 2's checker on its own roots, as for Propositions R3$'$ and R4$'$).

**Application.** With $w_Q=\frac{25}{16}$ and $\theta_Q=\frac{3515297}{744}$: $\theta_Q-\kappa_6w_Q=4725-\kappa_6\big(\frac14+\frac{25}{16}\big)=\theta_T$, so
$$\tau=\theta_T=\frac{14058613}{2976}=4723.996304,\qquad\frac{\tau}{13440}=\frac{14058613}{39997440}=0.351488,$$
for every $f'$ with $\frac{M+62f'}{63}\le\theta_T$, that is $f'\le\frac{290528307}{61504}=4723.730278$. On the record of run J this needs the two exact statements

- **(K$_b$)** every recorded orbit with $K_5>\frac{290528307}{61504}$ is $\bar Q$, D or E;
- **(Q$_b$)** every recorded orbit with $K_5>\frac{290528307}{61504}$ and $\omega_5<\frac{29}{16}$ passes the $\bar Q$ test and has $\omega_5\ge\frac{25}{16}$.

In general, with $f'$ = the largest $K_5$ of a recorded orbit without a kind and $w$ = the smallest $\omega_5$ of a recorded orbit above $f'$ (provided all recorded orbits above $f'$ with $\omega_5<\frac{29}{16}$ pass the $\bar Q$ test): $\tau=\max\big(\frac{M+62f'}{63},\ \theta_T,\ \frac{3515297}{744}-\kappa_6\min(w,\frac{29}{16})\big)$; for instance $4724.0309$ if $w=\frac32$. Expected record of run J (structure agent: $\bar Q$ 20,163 orbits with smallest $\omega_5=\frac{25}{16}$, D 145,635 with $\frac{17}{8}$, E 11 with $\frac{41}{16}$, two orbits without a kind at $\frac{37484529}{7936}$): (K$_b$) and (Q$_b$) hold with $f'=\frac{37484529}{7936}$.

New inputs against Section 5: Proposition S8E-b **[proven]** here, to be checked; Proposition R7 **[computed]**, to be repeated by a second checker; the record statement (Q$_b$) in place of (W). Everything else is as in the table of Section 5. No new leaf rule and no level-7 statement is used.

**Why level 6 stops here without a new rule.** $\theta_T$ comes from case (a): a pair with a top-blind member, where $13440H_6=4725$ is attained (partitions that are 2-blind with a top) and only $\omega_6\ge\frac{29}{16}$ is known. Going below needs the trees of the top-blind positions with the exempt leaf and then the step to level 7 (`reductions/level7-plan.md`).

## 7. Files

`reductions/corollary-S8E.zip`: `ketest.cpp` (sha256 `3f37ded1559653999769bbd038413e52235bf0cf81f4a757720bdc50acf42322`), logs `ketest_kindE_orbits5.log`, `ketest_lift4_above.log`, `ketest_probe4722_NONE_33.log`, `ketest_none_4723_3529.log`, `none_4723_3529_omega.log`, `swapcheck.py` with `swapcheck.log`, the input lists; version 2: `enode_forced.cpp` with `enode_forced_80.log`, and `l6b/` (`l6b_close.py`, `manifest.txt`, `run1.log`, `run2.log`, the node file `pair_classes.nodes.txt`; `pbb.cpp` and `tree_check_fast.cpp` are those of `reductions/level7-w2.zip`, directory `level6/`). `komega_list`, `kdtest`: `reductions/run-checks.zip`.
