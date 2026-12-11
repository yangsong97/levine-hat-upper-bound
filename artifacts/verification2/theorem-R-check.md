# Check of Theorem R (`structure/theorem-R.md`, version 1)

Verifier 2, 2026-11-13. Requested by the orchestrator. **Preparation only: nothing here is part of a listed bound; no tree and no record is checked.** Labels: **proven** = argument re-derived by me; **computed (exact)** = by my own programs, written from the definitions (`verification2/frame-lists-check.md`); **data** = taken from the author's files as data. None of the author's programs was read or run.

Read: `structure/theorem-R.md`, version 1, sha256 `032fd9f86db9818fe9b1571d657470b45e296c76b9cb415b0166fb3f8f1c5d56` (all nine sections); `structure/theorem-R-nodes.zip`, sha256 `492a9a8d98d128848796409f584aa328c44a94496dce872372dc3002c385c50a` (node files, index files, `PHI.txt`, `PHI56_9.txt`; no program); `reductions/corollary-S9-F.md`, version 2, sha256 `cbd28a95aa1a8b8d11ffbde54e22492f8f76ef15974367d46288a1a8d7566e40`, for the inequality $(*)$.

## 0. Verdicts

| Asked | Verdict | Kind |
|---|---|---|
| (1) Statement (Section 2) and proof of the reduction (Section 3, seven steps, no exchange step) | **VERIFIED as a proof, given the computed lists.** No gap, no error in the steps. One wording point (Section 1 below): the bracket at the end of Step 4 is not right as worded. It does not touch the proof or the lists. | proven |
| (2) The two files of 1,506 nodes | **They are the lists I enumerated.** Both hashes are the stated ones. Every line is a case of my own list of its pattern and mode, and each of my 1,506 classes contains exactly one line. The relaxed file is my relaxation in every $R_iG$ line and equal elsewhere. | computed (exact) |
| (3) Section 7: (K1), (K2), (K3), one weight and one threshold per pattern, the use of $(*)$, Remarks (i) to (iii) | **The claims of the section follow, given $(*)$ for the names T, Q, D, $R_1,\dots,R_9$.** (K1) to (K3) are hypotheses on a record and are stated as such. One thing has to be done in the corollary and is not done by this section: $(*)$ is proven in `corollary-S9-F.md` for the five names T, Q, D, E, F; with the new names it needs the same three steps again, with (K2) in the place of ($\Omega$) (Section 4 below). | proven, given $(*)$ |
| (4) The clause of the $R_iD$ nodes; "completions with the free label in its home block are completions of an image of the $R_iT$ node" | **Correct.** Proven, and checked on all 3,456 D cases of my lists: each comes from exactly one top-blind case of my list $R_iT$ by making one label free. | proven and computed (exact) |

I also have to correct a sentence of my own check of Theorem F (Section 6 below). It does not change any verdict.

## 1. Section 3, step by step (proven)

- **Step 1 (reference position).** The stabiliser of a hyperplane induces all of $G_5$ on its labels; two identifications differ by an element of $G_5$; the map $x\mapsto x+(c\cdot x)\,32$, $c<32$, $c\cdot w=1$, fixes every label of $T_{32}$ and takes $T_w$ to $T_{w-32}$. This is Step 1 of Theorem F, which I checked. With a pattern in place of a partition, "$\varphi(P)|_{T_{32}}$ is a completion of $\gamma(\Pi_i)$, and a lift of $\gamma^{-1}$ makes it a completion of $\Pi_i$" is right, because a completion of $\gamma(\Pi_i)$, moved by $\gamma^{-1}$, is a completion of $\Pi_i$ by the definition of the image of a pattern. Correct.
- **Step 2.** The second patterns are those of Theorems D, E, F, and for (G) the 833,280 images of $\Phi$; in each case the blocks of the second pattern are different blocks of $P$, for (G) by the definition of a completion. Correct. My program finds 833,280 images by closing $\Phi$ under generators of $G_5$.
- **Step 3.** $\sigma$ is a partial injection because the $F_j$ are different blocks of $P$ (this is where "the blocks of $\Pi_i$ lie in different blocks" is used) and so are the $S'_k$. Conditions 1 and 2 are necessary. The remark on the directions 3, 16, 19 is right: a label that the first pattern leaves free gives no condition. Correct.
- **Step 4.** The omission is justified: a case in which the first pattern puts $l'$ into the block identified with its home block contradicts (D2). Correct. **The bracket is not right as worded.** It says "$l'$ never lies in $T_{32}$ in a consistent case; so nothing is left out". In my enumeration, for every pattern, 768 pairs (D pattern, $\sigma$) satisfy conditions 1 and 2; in 384 of them $l'$ lies in $T_{32}$, the first pattern places it, and always in the block identified with its home block: these 384 are left out by this step (3,456 in the nine lists). In the 384 that remain, $l'$ never lies in $T_{32}$ (this is what Section 5 says, correctly). So something is left out, rightly; "nothing is left out" is true only if "consistent case" is read as "listed case". The lists are the same either way.
- **Step 5.** The three sub-cases (two labels of the first pattern; two of the second; one of each) give "equal numbers exactly if in one block of $P$". Correct. That the list contains every admissible $(g,\text{pattern},\sigma)$ is [computed]: by construction in my program, which takes all $g$, all second patterns and all extensions of the forced values.
- **Step 6.** The elements of $G_6$ that fix every label of $T_{32}$ are the 64 maps (checked for Theorem F), and an element that maps $T_{32}$ to itself induces an element of $G_5$ that must take $\Pi_i$ to itself; so $|H_i|=64\,|\mathrm{Stab}(\Pi_i)|$. My program builds $H_i$ by brute force over all of $G_5$: orders 8,192, 2,048, 2,048, 12,288, 3,072, 2,048, 512, 1,024, 1,024, i.e. stabilisers 128, 32, 32, 192, 48, 32, 8, 16, 16, as in the table of Section 1 of the note. It applies **every** element to every case: images that are not a listed case: 0 in all 36 lists; the classes are the orbits. In (RD) the free label is carried along, so the clause holds for the class node. Correct.
- **Step 7 (relaxed nodes).** Immediate from the definition of a completion; making labels free commutes with the maps of $G_6$. Correct.
- **Remarks (i) to (iii).** (i), (ii) correct. (iii) [computed]: in my 36 lists no case has the two labels of a direction in one block, and the proof nowhere uses that $P$ is pair-free.
- **Statement and Corollary of Section 2.** The statement is what the proof gives. The Corollary is immediate: an invariant property passes from the completions of the nodes to their images, and for (RD) the clause is the one of the statement.
- **Summary, "a pair of kinds $R_i$, $R_j$ is covered by $R_iG$".** Correct: $\Pi_j$ with the partner labels made free is $\Phi$, so kind $R_j$ implies kind frame [computed: each $\Pi_i$ contains $\Phi$ with the same block numbers].

## 2. The numbers of the text against my enumeration (computed, exact)

`verification2/frame-lists-check.md` has the tables. Here only what the text of Theorem R states:

| Statement of the note | Mine |
|---|---|
| Section 1: the nine pattern strings, blocks, stabilisers 128, 32, 32, 192, 48, 32, 8, 16, 16, images $=|G_5|/$stabiliser | strings equal to `PHI56_9.txt`; stabilisers by brute force: equal; images: equal |
| Section 1: 833,280 images of $\Phi$ | 833,280 |
| Section 4, table: T 16 cases, 1 class; D 384, 6; Q 224/240/240/288/336/240/240/288/288 cases in 10/15/15/9/15/12/15/15/15 classes; G 2,176/2,744/2,744/3,456/4,344/2,744/2,680/3,456/3,456 cases in 90/165/165/86/170/128/170/174/174 classes | equal in all 36 entries |
| Section 4: images outside the lists 0 | 0 in all 36 lists, with every element of $H_i$ |
| Section 5: top-blind second member only for $g\in\{4,7\}$ | $g\in\{4,7\}$ for every pattern |
| Section 5: $R_iD$ = the 16 cases of $R_iT$ × 24 labels outside $T_{32}$; the free label never in $T_{32}$, never placed by the first pattern | so in my lists (Section 5 below) |
| Section 5: placed labels 80 (T), 79 (D), 80 or 84 (Q), 80 to 88 (G) | equal |
| Section 5: 954 / 126 / 2 / 240 nodes with 0 / 4 / 6 / 8 half-placed directions; relaxed nodes with 46, 50, 54 free labels (240 with 54); 1,321 distinct | equal (67 with 46, 61 with 50, 240 with 54); the classes 73 and 74 of $R_1G$ relax to the same node |
| Section 0: 1,138 nodes without half-placed directions (the D free label apart) | $9+54+121+954=1{,}138$ |
| Section 6: 348 children of the 54 D nodes | 348 (30, 36, 36, 42, 48, 36, 36, 42, 42) |
| Section 8: $f_6$ and the 18 thresholds $\theta_i$ for $f'=4722$ and $f'=\frac{292755}{62}$ | recomputed as exact fractions from $M=\frac{2351283}{496}$, $\kappa_6=\frac{103}{186}$ and the stated $w_i$: all equal |

Not recomputed: the weights $w_i$ themselves and everything else in Section 8 (statements about the known list and the record of run K), the second enumeration `gcheck.py`, the author's test on explicit partitions. My own test on explicit partitions for the nine lists $R_iG$ is in `frame-lists-check.md`, Section 4.

## 3. The two node files (computed, exact)

`r1506_check.py`, `r1506_check.log`.

- sha256 of `r_class_nodes_1506.nodes.txt`: `c5635e7db5549c7c6c07e60a836fbc1113596428d8637dbdcb4c4ae7389b3dff`; of `r_class_nodes_1506_relaxed.nodes.txt`: `140a733a2f821b4a26bee798f423be6d5c11a87b30bb013531e988e7d3c0b1a6`. Both as stated.
- The 81 per-list files of the zip (`r{i}t`, `r{i}d`, `r{i}q`, `r{i}g` with `.nodes.txt` and `.idx`, and `r{i}g_relaxed.nodes.txt`) are byte-identical to those of `frame56-sample-nodes.zip` and `frame56g-sample-nodes.zip`, which I compared with my lists before.
- The 1,506-line file is the concatenation of the per-list files in the stated order $R_1T$, $R_1D$, $R_1Q$, $R_1G$, …, $R_9G$ (9 + 54 + 121 + 1,322 lines). The relaxed file differs from it in 368 lines; in every $R_iG$ line it is my own relaxation of the node, elsewhere it is equal.
- Directly: every one of the 1,506 lines, with $g$ and the free label from the index, is a case of my list of its pattern and mode; lines that are not: 0. My lists have 1,506 classes, and each contains exactly one line.

## 4. Section 7 (proven, given $(*)$)

**What the section claims, and why it follows.** Names: T (top-blind), Q (member of B\*), D, and $R_i$ for the smallest $i$ such that the line is of kind $R_i$. Given $(*)$ in the form "the two restrictions have names $X_0,X_1$ and $13440H_6(P)>f_6+\kappa_6\max(w_{X_0},w_{X_1})$":

- If the name on $T$ is $R_i$, then $P|_T$ is of kind $R_i$ and $13440H_6(P)>\theta_i$. If the other name is T, Q or D, the other restriction is top-blind, a member of B\* or of kind D, and (RT), (RQ), (RD) give a node of $R_iT$, $R_iQ$, $R_iD$, for D with the clause. If it is $R_j$, the other restriction is of kind frame and (RG) gives a node of $R_iG$. So the family $\mathcal F_i$, closed at a threshold $\le\theta_i$, serves every pair with a member named $R_i$. **Correct.**
- One weight and one threshold per pattern: nothing in Sections 1 to 6 uses a weight. The common threshold $\theta_R$ is the special case. **Correct.**
- Remark (i): for names $R_i$, $R_j$ take as $T$ the member with the larger weight, say $w_i\ge w_j$; then $\max(\theta_i,\theta_j)=\theta_i$ and $\mathcal F_i$ at $\theta_i$ is enough. **Correct.**
- Remark (ii): for names $R_i$ and $X\in\{T,Q,D\}$, $(*)$ gives a bound $\ge\theta_X$, so a list $R_iX$ closed at $\theta_X$ serves for every value of $w_i$. **Correct.** (It is the stronger tree statement: on the known weights $\theta_X<\theta_i$.)
- Remark (iii): a tree closed at a threshold certifies nothing at a smaller one. **Correct.**
- (K3) implies (K1), since kind $R_i$ implies kind frame. **Correct.** If no line has the name $R_i$, no pair has a member with that name and the lists of $\Pi_i$ are not used. **Correct.**

**What the section does not do, and the corollary must.** $(*)$ is proven in `corollary-S9-F.md` (Proposition S9a-F, proof, steps 1 to 3) for the five names T, Q, D, E, F and the hypothesis ($\Omega$): every record line above the floor with the name $X$ has $\omega_5\ge w_X$. With the names T, Q, D, $R_1,\dots,R_9$ the same three steps give $(*)$ if (a) every restriction that the steps produce has one of these names, which is (K3) together with the record statement of the corollary, and (b) ($\Omega$) holds for each name, which is (K2) for the $R_i$. I verified those steps for the five names (`corollary-S9-F-check.md`); I see nothing in them that depends on which names are used. But this is a statement of the new corollary, not of Theorem R, and it is not yet written.

**(K1), (K2), (K3)** are stated as hypotheses on the lines of a record, each with a test by a program. That is the right standing: on the known list they are [computed on a known-only list] by the author, and I did not check them, the test programs, or the table orbit → pattern.

## 5. The clause of the $R_iD$ nodes (proven; computed on all cases)

**Statement.** For an $R_iD$ node $N$ with free label $l'$ and home block $h$: (a) a completion of $N$ in which $l'$ lies in the block $h$ is a completion of an image of the $R_iT$ node under $H_i$; (b) so, for a $G_6$-invariant property, it is enough to treat the completions with $l'$ outside $h$, and those are what (RD) produces.

**Proof.** $N$ is the node of a case $(g,(\rho',t',l'),\sigma)$: the first pattern and the 47 labels of the top-blind pattern $(\rho',t')$ other than $l'$. If $l'$ lies in the block of the other 15 labels of its class block, the 48 labels of $(\rho',t')$ lie in three different blocks of $P$ as the top-blind pattern says, so $P|_{T_g}$ is top-blind with this pattern, and $\sigma$ is the identification of the case $(g,(\rho',t'),\sigma)$ of mode T. By Step 5, $P$ is a completion of the node of that case, which is $N$ with $l'$ put into $h$; by Step 6 that node is an image of the one class node of $R_iT$. $\square$

**Computed** (`d_clause_check.py`, on all 3,456 D cases of my lists, not only the 54 class nodes): for every D case there is exactly one case of my list $R_iT$ with the same $g$ whose node, with $l'$ made free, is the D node; each of the 16 T cases gives 24 D cases; $l'$ never lies in $T_{32}$ and is never placed in the D node; its partner is always placed, in a block other than the home block. $R_iT$ is one class for every $i$. So the children by rule (L), "$l'$ in a block other than the home block and the block of its partner, or in a new block", are $k-1$ for a node with $k$ blocks: 348 in all.

## 6. Correction of my own check of Theorem F

Step 4 of `theorem-F.md` has the same bracket as Step 4 here. My report `verification2/theorem-F-check.md` repeated it: "In my enumeration no such case occurs" (Section 1) and "cases left out by Step 4: 0" (Section 2). **That was wrong.** My own logs of the lists $F_1D$ and $F_2D$ show, as here, 768 pairs (pattern, $\sigma$) with consistent forced identifications, of which 384 are left out by Step 4 and 384 are the cases. I have corrected the two sentences (the report is now sha256 `e4648fb4a55b744d9339dd38443d7c8c04b08d49b52ee9cf736b8da82bc4c724`; the earlier version was `0146ce6c2f0220235f98025fbb117ed4d1e67e6c5fec77200ec492a3f2779a24`). Nothing else changes: the lists, the classes, the comparison with the published nodes and all verdicts of that report are as they were; my check of Theorem E had the right number.

## 7. Remarks for the author (wording; nothing is wrong in substance)

1. Step 4, bracket: say "in the listed cases $l'$ never lies in $T_{32}$" and drop "so nothing is left out", or give the number left out (384 per list by my count). The same in `theorem-F.md`, Step 4.
2. Section 7: say that $(*)$ for the names T, Q, D, $R_1,\dots,R_9$ is to be proven in the corollary from (K2) and (K3), by the steps that give it for the five names.
3. Section 2, (R$'$): the relaxed nodes are a valid cover; whether they are the form that is built is open (the designs agent's sizing). If a list of roots obtained from the pinned nodes replaces them, it needs a statement of its own; see `frame-lists-check.md`, Section 5, for what the full expansion by rule (L) would be (6,904,459,133 roots for the 368 nodes), and why a recipe has to be stated.

## 8. Not checked

- (K1), (K2), (K3) on any list; the programs `rtest`, `frtest`, `kind_test`; the table orbit → pattern; the weights $w_i$; Section 8 apart from the arithmetic of the thresholds.
- The disjointness statement of Section 1 (`overlap5.py`), which the proof does not use.
- The author's programs, its second enumeration and its test on explicit partitions.
- $(*)$ for the new names (not written yet), the corollary, any tree, any record.
- Version 2 of the theorem (announced: a statement on lists of roots for the pinned nodes).

## 9. Files

`verification2/theorem-R-check.zip`: `r1506_check.py`, `d_clause_check.py`, `text_numbers.py` with their logs; `SHA256SUMS`. My lists and my enumerator are in `verification2/frame-lists-check.zip`.
