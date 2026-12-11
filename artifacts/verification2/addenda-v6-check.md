# Check of `reductions/d6-shallow-addenda.md` version 6, Sections 4.10 and 4.11, and of the (EE) certificate for the 654 orbits

Author: Verifier 2. Text checked: version 6, md5 `87690dc17611f82900c762b1a616be18` (145,186 bytes). Earlier reports on
this file: `shallow-addenda-check.md`, `structure-theorem-check.md`, `addenda-v5-check.md` (all under `verification2/`).
Files checked as data: `reductions/exception-pair-nodes-K4730.zip` (sha256 `6554d848...a8b1`),
`reductions/eecover-containment-K4730.zip` (`b227dd6d...715b`), `structure/pair-classes.zip` (`a59fdc24...697e`),
`structure/universal-nodes-N2-N3.md` (version 2, `5baedf77...a11e`), `reductions/exception-nodes-K4730.zip` (`254459e9...bc96`).
Own programs and logs: `verification2/addenda-v6-check-code.zip`. No code of another agent is used.

Labels: **proven** (proof re-derived by me), **computed** (exact, my own program), **read**.

## 0. Verdict

| Item | Verdict |
|---|---|
| Section 4.10, Lemma U8 as printed | VERIFIED: it is the statement I verified in the README of the node file; parts regrouped; (b) is now stated for every node that contains $e$, which is correct (2.1) |
| Section 4.11, definitions, "contained" | correct (2.2) |
| Proposition EE (covering) | **VERIFIED**, no error, no gap (2.3) |
| Corollary S5 | **VERIFIED**; two wording points W1, W2 (2.4) |
| Lemma U9 | **VERIFIED**; computed on all 17,168 stabiliser lines (2.5, 3.3) |
| Step 1 (enumeration is exhaustive) | **VERIFIED** as an argument (2.6) and reproduced: same counts on all 20,274 (root, flat) pairs (3.1) |
| Steps 2, 3 (signature nodes, representatives) | **computed, confirmed on all 297,800,512 pair nodes**: every pair node, with every $\iota$, contains an image of one of the 19,100 listed nodes under maps of U8 and U9 (3.2) |
| Step 4 (containment table) | **computed, confirmed**: 19,100 of 19,100 rows (3.4); also found independently of the table by exhaustive search (3.5) |
| Step 5 (trees of the class nodes) | **not checked**: no certificate file was published when this was written |
| Checklist | sufficient for S5; which items are tied to a file today: Section 4 |
| Points P1 to P4 of my version-5 report | taken in as meant (Section 5) |
| General form (b) of 4.11 | not checked (depends on `structure/lift-lemma.md`); my own re-enumeration at pattern level is in 3.6 |

## 1. What is claimed

For a floor $f$ with a non-empty exception set, Corollary S5 gives $K_6\le\tau$ for all pair-free partitions of
level 6, hence $V_2\le\tau/13440$, from: (CERT$'_f$), (MAX), Theorem W2, closed nodes $U$, $V$ for every exception
orbit, and the covering condition (COV) for pairs of exceptions. Section 4.11 proves (COV) for the 654 known
orbits with $\mathcal U$ = 12 class-only nodes, up to the closure of these 12 nodes.

## 2. Proofs

**2.1 Lemma U8 (Section 4.10).** $\varphi_{c,s}(x)=x+(c\cdot x+s)\,32$, $c<32$, $c\cdot g=0$. (a) $\varphi^2=\mathrm{id}$ because
$c\cdot32=0$; the image of $\{x:a\cdot x+b=1\}$ is $\{y:(a+(a\cdot32)c)\cdot y+b+(a\cdot32)s=1\}$: labels with $a<32$ are
fixed, $(a,b)\mapsto(a+c,b+s)$ for $a\ge32$; $\varphi(x+g)=\varphi(x)+g$, so it acts on the points of $T_g$. (b) holds
for every element of $G_6$ that fixes the labels of $T_{32}$. (c) as in the README, verified there on all 20,928
maps (my program `u8check.py`, earlier verdict). The counts 20,928 and 1,536 are the ones of my version-5 report.
The sentence about my exhaustive check (the nodes $U$, $V$ are exactly the consistent positions of a top-blind
second member, 3,422 orbits, 31 flats) is what that report says. **proven / computed**

**2.2 Definitions.** An exception on $T_w$ is well defined (two transports onto $T_w$ differ by an element of $G_5$).
$N(e,x,\iota)$ is a partition of the labels of $T_{32}\cup T_g$: $x|_G=e|_G$ gives a bijection between the blocks of $x$
and of $e$ that meet $G$. If $P|_{T_{32}}=e$ and $P|_{T_g}=x$, a private block $B$ of $x$ can share a block of $P$ only with
a private block of $e$ (a label of $G$ in that block of $P$ would belong to $B$), with at most one, and two private
blocks of $x$ not with the same one: so $P$ is a completion of exactly one $N(e,x,\iota)$. "Contained" is the right
notion: completions of $\nu$ are completions of $\mu$ because the definition of a completion (Section 4.9) is an "if
and only if" on the placed labels. **proven**

**2.3 Proposition EE.** Re-derived step by step. (i) A transport onto $T$ is the restriction of some
$\Theta\in G_6$ with $\Theta(T_{32})=T$: the affine bijection $\mathbb F_2^6/\langle32\rangle\to\mathbb F_2^6/\langle w\rangle$
lifts (choose $A\in GL(6,2)$ inducing its linear part, $A\,32=w$), the complement is carried along. (ii) After
$\Theta^{-1}$: $P|_{T_{32}}=e$ and the second hyperplane is $T_w$, $w\ne32$, so $w=g$ or $g+32$ with $1\le g\le31$. (iii) For
$w=g+32$ the map $x\mapsto x+(c\cdot x)32$, $c\cdot g=1$, fixes every label with $a<32$ and sends $(32+a',b)$ to
$(32+a'+c,b)$; $T_{g+32}\setminus G=\{32+a':a'\cdot g=1\}$ goes to $\{32+a'':a''\cdot g=0\}=T_g\setminus G$. (iv) $x=P|_{T_g}$
is an exception (image of one under $G_6$) and $x|_G=e|_G$. (v) $P$ is a completion of $N(e,x,\iota)$ (2.2), hence of
$\psi(\mu)$, and $\psi^{-1}(P)$ is a pair-free completion of $\mu$. No property of any other hyperplane is used, so
partitions with three or more exception members are covered by the same statement. **proven**

**2.4 Corollary S5.** The case distinction the proof uses, written out:

1. Suppose $P$ pair-free with $K_6(P)>\tau$. Counting step of S4$'$: $\sum_TK_5(P|_T)\ge63K_6(P)>63\tau$; $T_0$ a
   hyperplane with the largest value, so $K_5(P|_{T_0})>\tau\ge\frac{M+62f}{63}>f$ (uses $f<M$); $T_1$ with the largest
   value among the other 62: $63\tau<K_5(P|_{T_0})+62K_5(P|_{T_1})\le M+62K_5(P|_{T_1})$ by (MAX), so
   $K_5(P|_{T_1})>\frac{63\tau-M}{62}\ge f$.
2. By (CERT$'_f$) each of these two restrictions (pair-free, $K_5>f$) is top-blind or equivalent to an element of
   $\mathcal R'_f$; an element of $\mathcal R'_f$ that is top-blind makes the restriction top-blind. So each of the two is
   top-blind or an exception with respect to $\mathcal E\supseteq$ representatives of $\mathcal E_f$; the two
   alternatives exclude each other.
3. Both top-blind: Theorem W2, $13440H_6(P)\le4725\le\tau$.
4. One top-blind, one exception: case (2) of the proof of Proposition E5. I re-read it for what it uses: the
   normalisation (as in 2.3), Lemma S1 (a), (b), and the definition of the nodes; not the order of the two values,
   not (L2) or (L3), no ceiling. $P$ is a completion of an image of a node $U$ or $V$; hypothesis (a).
5. Both exceptions: Proposition EE; hypothesis (b).
6. In every case $K_6(P)\le13440H_6(P)\le\tau$, a contradiction.

The distinction is complete. Hyperplanes other than $T_0$, $T_1$ play no role, whether their value is above or below
$f$: the three closing statements are about all pair-free completions. (L1), (L2), (L3) are not used, and no list
of top-blind partitions. The step from "$K_6\le\tau$ for all pair-free $P$" to $V_2\le\tau/13440$ is the one of
Corollaries S3, S4$'$. **proven**

Wording points. **W1**: the proof should begin with "let $P$ be pair-free with $K_6(P)>\tau$"; as printed, the
supposition is only implied by the reference to the counting step. **W2**: "(COV) holds with some $\tau_c\le\tau$":
(COV) as displayed does not contain $\tau_c$; meant is "the hypotheses of Proposition EE hold for a set $\mathcal U$
with some $\tau_c\le\tau$". A remark on the rules: the hypotheses (a), (b) are statements about $13440H_6$; a leaf
closed by (D) proves this only with $\Omega=0$ in rule (D). The text says so for its own closures; a checker of
the trees has to enforce it.

**2.5 Lemma U9.** $\hat\sigma$: $x\mapsto\hat Ax+t$, $\hat A=A\oplus1$, complement if $\varepsilon=1$. On labels
$(a,b)\mapsto(\hat A^{-T}a,\ b+\hat A^{-T}a\cdot t+\varepsilon)$: for $a<32$ this is $\sigma$; for $a=32+a'$, $a'\ne0$:
$(32+A^{-T}a',\ b+A^{-T}a'\cdot t+\varepsilon)$, the image of $(a',b)$ under $\sigma$ moved to the outer directions; for
$a=32$: $(32,b+\varepsilon)$ since $32\cdot t=0$. $T_g$ goes to $T_{\hat Ag}=T_{Ag}$, $G$ to the corresponding flat, $e$ to
itself, hence $A_g(e)$ onto $A_{Ag}(e)$, signature nodes onto signature nodes. In the file format the last number
of a stabiliser line has to be this $\varepsilon$ (the constant term of the flip function of $\sigma$); with another
value the extension would not be in $G_6$. **proven**; computed in 3.3.

**2.6 Step 1 is exhaustive.** Let $x=\mu(e')\in A_g(e)$. $\mu^{-1}(G)$ is a hyperplane $T_{g'}$ of level 5 and $\mu$
restricts to an isomorphism of $e'|_{T_{g'}}$ onto $e|_G$. Two transports $\mu_1,\mu_2$ with the same restriction: $\mu_2\mu_1^{-1}$
is an element of the level-5 group of $T_g$ that fixes every label of $G$. Its linear part fixes $G$ pointwise, so it
is $a\mapsto a+(a\cdot32)\,c$ with $c\in G\cup\{0\}$ (invertible only then); its flip function vanishes on $G$, so
$a\cdot t=\varepsilon$ for all $a\in G$, which forces $\varepsilon=0$ (a linear functional on a space of dimension 4 is
not constant 1 off the origin) and $t\in\{0,\overline{32}\}$. These are the 32 maps of U8. Conversely every
isomorphism of the two level-4 partitions extends to a transport. So $A_g(e)$ is exactly the set of the
$\mu(e')$ over all $e'\in\mathcal E$, all $g'$, all isomorphisms and all 32 extensions. **proven**

## 3. Computations (all exact; own programs)

**3.1 The sets $A_g(e)$** (`ee4.cpp`). Own isomorphism classes of the $654\times31$ restrictions (1,930 classes; all
isomorphisms by backtracking; 191,729,484 flat isomorphisms, the number of the text). (i) By the formula
$|A_g(e)|=\sum32\,|\mathrm{Aut}|/|\mathrm{Stab}(e')|$ over the members of the class; (ii) by enumeration of all images
with removal of duplicates, which checks "images $\times|\mathrm{Stab}|$ = maps" for every (root, flat, orbit): 0
violations. Both give the table `exc4730.ag.txt` on all 20,274 pairs; sum **297,800,512**; values 8 (1,848 pairs),
16 (76), 32 (38), 6,144 (2,374), 8,192 (10,112), 24,576 (242), 34,816 (5,584). Digests of every set (sha256 of the
sorted node strings per root and flat): `dig654.txt` in the code zip.

**3.2 Coverage, on every pair node** (`ee4.cpp` mode `sig`, `eemaps.cpp`, `eecheck.py`). For every root, flat and
every transport (6,135,343,488 maps) the signature node is formed from my own data: the labels of $e$ and the outer
labels of $x$ that are class labels by my own $\bar Q$ system of the source orbit (`qbar_own.cpp`, 3.7; the frames
file of the zip is not used). Result:

| kind | signature nodes, private blocks kept apart | pair nodes carried | with all variants $\iota$ |
|---|---|---|---|
| OO | 251,136 | 277,250,048 | 251,136 |
| TT | 80,208 (40,368 without, 39,840 with one private block) | 20,533,248 | 116,352 |
| WW | 17,216 | 17,216 | 17,216 |

- The kind of the source member equals the kind of the flat for the root in all cases (0 mixed pairs).
- The sha256 of each of the three sorted sets, in the line format of the README, is equal to the README's
  (`54edb530...3c24`, `9f5aee5c...2210`, `54d19c7f...2537`).
- From the 19,100 listed nodes, all images under the 32 maps of U8 and the stabiliser maps of U9 (15,313,408
  applications, written from the definitions): 384,704 distinct nodes, and this set **is** my set: 0 of my nodes
  missing, 0 images that are not signature nodes.
- The 19,100 listed nodes are signature nodes of mine (OO 3,376, TT 13,582, WW 2,142; all distinct).

Since $N(e,x,\iota)$ contains its signature node with the variant given by $\iota$, every pair node contains an image
of a listed node under an element of $G_6$ that fixes $e$. No sampling was used.

**3.3 Lemma U9 on the file** (`eemaps.cpp`). All 17,168 stabiliser lines: each is a permutation of the 62 labels
induced by an element of $G_5$ (linear part bijective, flips affine), maps the partition $e$ to itself, and has
its last number equal to the constant term $\varepsilon$; the lines of a root are pairwise different and as many as
my own count of the stabiliser. By 3.2 every image of a listed node is a signature node.

**3.4 The containment table** (`contcheck.py`). For each of the 19,100 rows $\psi$ is applied to the class node
through the point sets of the labels ($x\mapsto Ax+t$ on the 64 points, complement if $\varepsilon=1$): $\psi$ is a
bijection; every placed label of the class node goes to a placed label of the pair node; the block map is well
defined, injective and equal to the column "blocks" (five blocks in the split classes 1, 3); the label formula of
the README agrees with the point-set image. Root, $g$, kind of every row equal the node index; every node occurs
once. Counts by class: 0: 3,376; 1: 4,064; 2: 4,976; 3: 2,044; 4: 2,498; 7 to 11: 38 each; 12: 1,298; 13: 654; 5 and
6 unused. The 14 class nodes of the zip equal the node lines of `structure/universal-nodes-N2-N3.md`, Section 6.

**3.5 Containment without the table** (`ucover.cpp`). Exhaustive search over $G_6$ (backtracking over the images
of a basis, every map found re-checked label by label) for an image of each class node in each of the 19,100
nodes: every node contains one; the class of the table is always among those found. The 76 nodes of classes 7
and 11 contain both, because **the class nodes 7 and 11 are images of each other under $G_6$** (each contains an
image of the other); all other class nodes are pairwise inequivalent. So eleven trees suffice for the twelve
classes used.

**3.6 Pattern level (for the general form; not a check of `lift-lemma.md`)** (`pairs_own.cpp`). Reference pattern on
$T_{32}$, all $g$, all 208,320 patterns on $T_g$, all 209 partial injections, the four consistency conditions of
`structure/universal-nodes-N2-N3.md`, Section 5: **1,528** consistent pairs (OO 384, TT 192, WW 952; none with
different types of the flat for the two patterns). Each of their nodes is an image of one of the 14 class nodes
(containment found by `ucover`, with equal numbers of placed labels and blocks): 384, 64, 64, 32, 32, 384, 384,
64 (classes 7 and 11 together), 32, 32, 32, 16, 8. The four conditions are necessary (a common label lies in one
block of $P$; the mixture rule of B\* for either member), so the list contains every configuration that can occur.
Sample of 2,100 three-member exception nodes of my earlier report: each contains a class node; 869 contain $N_3$.

**3.7 The pattern $\bar Q$** (`qbar_own.cpp`, from the definitions of `structure/bstar-orbits.zip`). 1,666,560
coordinate systems, 208,320 patterns, 8 systems per pattern with the same mixture rule, $F$ and $W$; 48 patterns
for each of the 4,340 pairs $(F,W)$; 10,080 level-4 patterns on each hyperplane, 16 level-5 patterns over each. All
654 representatives are $\bar Q$-blind for exactly one pattern and belong to B\* there; their restrictions: 24 of
type O, each $\bar Q$-blind for exactly one level-4 pattern; 4 of type T and 3 of type W, for none.

## 4. The checklist

| | item | sufficient for its role in S5 | tied to a file with a second check today |
|---|---|---|---|
| 1 | (CERT$'_f$) from a run with rule (TB) | yes, with Proposition TB1 and the hypotheses of P1 | **no**: no such run exists yet; engine version, its (LM), (SH), node-locality; for $f=\frac{18766185}{3968}$ a $d=4$ list of floor $\le f$ (for $f=4730$: `F4730`, see `d4list-source-check.md`) |
| 2 | recorded set re-evaluated, orbits | yes | **no** (depends on 1) |
| 3 | $\mathcal E_f$ = the 654 orbits | yes; "contained in the 654" would suffice | **no** (depends on 1) |
| 4 | (MAX), $\tau$ | yes; $\tau=\frac{147808243}{31248}$ and $\frac{28150327}{5952}$ re-computed | yes (listed result) |
| 5 | Theorem W2 | yes | yes |
| 6 | nodes $U$ (2,616 + Lemma U8), $V$ (1,536) closed at 4725 for all pair-free completions | yes | **no file**: two closures are reported, no certificate or manifest is published; the node set itself is confirmed |
| 7 | (COV) at 4725 | yes | Steps 1 to 4: yes (Section 3); **Step 5: no** |
| 8 | S5, Lemma 1, $V_2\le\max H_D$ | yes | yes |

The eight items are the hypotheses of S5 and nothing is missing. A bound below 0.352033 can be listed when items
1 to 3, 6 and Step 5 exist as files and are checked.

## 5. Points of my version-5 report

P1 (node-locality or the modified completeness induction; $g_i$ per node; side conditions): in the text as meant.
P2 (list-free rules): the excluded rules are the right ones ((S+) with cap (c2), (H)(ii), (M)); the ceilings are
stated. P3, P4: corrected. Tests T6, T7 are not from me; both are sound (T6 is item 2 of the checklist; T7 is a
falsification test of the search path).

## 6. Not checked

- Any closure: nodes $U$, $V$, class nodes, pair nodes; `tree_check.py`, `pbb`.
- `ee_cover.cpp`, `ee_nodes.py`, `contain.py`, `contain_verify.py`, `pairs6.cpp`, `orbits6.py` as code.
- The count 27,874 of signature nodes modulo the 32 maps and the per-root figures (the expanded sets are checked).
- The general form (b) and `structure/lift-lemma.md`; classes 5 and 6.
- Everything outside Sections 4.10, 4.11 and the changed paragraphs of 4.8, 4.9 (unchanged from version 5 by diff).
