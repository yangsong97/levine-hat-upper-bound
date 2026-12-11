# Lists of $d=4$ partitions above a floor, by a refined frame bound

Author: literature agent. Programs and logs: `literature/d4-lists-code-logs.zip`; orbit files: `literature/d4-lists-orbits.zip`.

## 1. What is computed and why

For an integer floor $F$ (unit $1/13440$) let $\mathcal L_F$ be the set of all partitions $P$ of the 30 non-constant
labels of the affine game of dimension 4 with $13440\,H_4(P)>F$. A $d=5$ search with threshold $F/13440$ needs
$\mathcal L_F$ twice: as its root list (every partition of the 62 labels with $H_5>F/13440$ has a hyperplane
restriction in $\mathcal L_F$) and as its level lists (a hyperplane restriction not in $\mathcal L_F$ is capped at $F$).
The proof obligation is **completeness**: no partition with $13440H_4>F$ is missing.

The repository `yangsong97/levine-hat-bounds` and my program `d4bb` (`literature/baseline-reproduction.md`) obtain
$\mathcal L_F$ by enumerating every partition whose frame-average bound exceeds $F$. At $F=4756$ that costs
$3.85\cdot10^{11}$ nodes in the repository's run (which has an additional lex-leader rule) and about $7\cdot10^{11}$ in
`d4bb` (kernel rule only; sampled estimate), and it grows by a factor of about 20 for every 16 units of $F$. The program `d4list` described here
adds one pruning rule, derived from the refined hyperplane average of the structure agent, and needs
$1.8\cdot10^9$ nodes at $F=4756$.

Statuses: Sections 2 and 3 are **proven** here. They were checked by the structure agent
(`structure/verification-solvers.md` Section 4, no error; its remark on parity is included in 2.3) and by Verifier 2,
who also read the source of the builder and of the orbit reduction completely and recomputed the lists down to
floor 4740 (`verification2/d4list-source-check.md`, no error; the proof of the kernel rule that it found missing
is now 2.5). Sections 4 and 5 are **computed**, exact integer arithmetic throughout.

## 2. The bounds

Notation: labels $(a,b)$, $a\in\{1,\dots,15\}$, $b\in\{0,1\}$, label index $2(a-1)+b$; the label covers the point
$x\in\mathbb F_2^4$ iff $a\cdot x+b=1$. A *frame* is $W=n^\perp\setminus\{0\}$ for $n\ne0$: 7 values of $a$, 14 labels,
a copy of the $d=3$ game; there are 15 frames and every $a$ lies in 7 of them. Each block of $P$ is kept
independently with probability $\frac12$; $U$ is the set of kept labels. $N_W(P)=2^{14}\cdot14\,H_3(P|_W)$ is the
integer score of the restriction to $W$ (known for all Bell(14) partitions from the exhaustive $d=3$ table).
$c^W_U(x)$ is the number of kept labels with $a\in W$ that cover $x$, and
$\mathrm{osc}_W(U)=\max_xc^W_U(x)-\min_xc^W_U(x)$.

### 2.1 Frame average (as in `d4bb`)

$13440\,H_4(P)\le\frac1{256}\sum_WN_W(P)$ (proof in `literature/baseline-reproduction.md`).

### 2.2 Refined frame average

The refined hyperplane average (`structure/notes-limits-and-solvers.md` B3; proof checked and tested in
`literature/verification-structure.md` Section 1) reads, for $m=16$,
$$H_4(P)\le\frac1{15}\sum_WH_3(P|_W)-\frac{\mathbb E_U[\min_W\mathrm{osc}_W(U)]}{2\cdot15\cdot14},
\qquad\text{i.e.}\qquad 13440\,H_4(P)\le\frac1{256}\sum_WN_W(P)-32\,\mathbb E_U\big[\min_W\mathrm{osc}_W(U)\big].\tag{R}$$

### 2.3 Lemma (oscillation from the set of half-kept pairs)

For a set $U$ of labels let $D(U)=\{a:\text{exactly one of }(a,0),(a,1)\text{ is in }U\}$. Then for every frame $W$
$$\mathrm{osc}_W(U)\ \ge\ \min\big(|D(U)\cap W|,\,2\big).$$

*Proof.* Put $f(a)=\mathbf 1[(a,1)\in U]-\mathbf 1[(a,0)\in U]\in\{-1,0,1\}$, so $f(a)\ne0$ iff $a\in D(U)$, and
$g_W(x)=\sum_{a\in W}f(a)(-1)^{a\cdot x}$. Since $\mathbf 1[a\cdot x+b=1]=\frac12(1-(-1)^b(-1)^{a\cdot x})$,
$c^W_U(x)=\frac12|U_W|+\frac12g_W(x)$ with $U_W$ the kept labels of $W$; hence
$\mathrm{osc}_W(U)=\frac12(\max g_W-\min g_W)$, an integer because $c^W_U$ is integer valued.
$g_W$ is a combination of the 7 non-trivial characters $x\mapsto(-1)^{a\cdot x}$, $a\in W$, which are orthonormal
for the uniform measure on $\mathbb F_2^4$ and have mean 0. Let $s=|D(U)\cap W|$.

- $s=0$: nothing to prove.
- $s\ge1$: $g_W\ne0$ and it has mean 0, so it is not constant: $\mathrm{osc}_W(U)\ge1$.
- $s\ge2$: suppose $\mathrm{osc}_W(U)=1$, i.e. $\max g_W-\min g_W=2$. Every value of $g_W$ is a sum of $s$ terms $\pm1$,
  hence an integer with the parity of $s$; two different values therefore differ by at least 2, so $g_W$ takes
  exactly two values $u$ and $u+2$. If the fraction of points with value $u+2$ is $p\in(0,1)$, mean 0 gives
  $u=-2p$; $g_W$ is constant on the cosets of $\langle n\rangle$, so $p$ is a multiple of $\frac18$, and $u$ integer
  forces $p=\frac12$, $u=-1$: $g_W=\pm1$ everywhere. Then the mean of $g_W^2$ is 1, but by orthonormality it equals
  $\sum_{a\in W}f(a)^2=s\ge2$. Contradiction; so $\mathrm{osc}_W(U)\ge2$. $\square$

Remark. The exact minimum of $\mathrm{osc}_W$ over all sign patterns with $|D\cap W|=s$ is $0,1,2,2,2,3,4,4$ for
$s=0,\dots,7$ (exhaustive over the $3^7$ functions; computed by the structure agent and recomputed by me). This
size-only function $\varphi$ is non-decreasing and may replace $\min(s,2)$ below (option `-phi`); it changes the
node count by less than $10^{-4}$, because the minimum over the 15 frames is almost always attained with $s\le2$.
The table indexed by the *set* $D\cap W$ is not monotone under inclusion (28 violating pairs) and must not be used
at a node.

### 2.4 The rule at a node of the search

The search places the labels in increasing index, so both labels of a pair $(a,0),(a,1)$ are placed in
consecutive steps. Consider a node with $K$ blocks at which the pairs $a\le a_0$ are completely placed (a half-placed
pair is ignored). For a keep pattern $z\in\{0,1\}^K$ of the existing blocks let
$$D_{\rm node}(z)=\{a\le a_0:\ \text{exactly one of the blocks of }(a,0),(a,1)\text{ is kept under }z\},\qquad
\omega=2^{-K}\sum_{z}\min_W\min\big(|D_{\rm node}(z)\cap W|,2\big).$$

**Claim.** For every complete partition $P$ below the node, $\mathbb E_U[\min_W\mathrm{osc}_W(U)]\ge\omega$; and $\omega$
does not decrease from a node to its descendants.

*Proof.* Blocks only receive further labels or are created; two existing blocks never merge. So in $P$ the two
labels of a placed pair lie in the same two (or the same one) of the existing blocks, and for every keep pattern
$z'$ of the blocks of $P$ that restricts to $z$ on the existing blocks, $D(U_{z'})\cap\{a\le a_0\}=D_{\rm node}(z)$, in
particular $D(U_{z'})\supseteq D_{\rm node}(z)$. By the lemma and monotonicity of $s\mapsto\min(s,2)$,
$\min_W\mathrm{osc}_W(U_{z'})\ge\min_W\min(|D_{\rm node}(z)\cap W|,2)$. The right side depends only on $z$, whose
coordinates are independent fair bits, so the expectation over $z'$ is at least $\omega$. The same argument with
a descendant node in place of $P$ gives the monotonicity. $\square$

**Node rule.** Let $B_W\ge N_W(P)$ be the frame bounds of `d4bb` at the node (the maximum of the $d=3$ table over
the completions of the current prefix of $W$, clamped at the root value). By (R) and the claim, every complete
partition below the node that is not discarded by the root rule has
$13440H_4(P)\le\frac1{256}\big(\sum_WB_W-8192\,\omega\big)$. The node is discarded when
$$\sum_WB_W-8192\,\omega\ \le\ 256F .$$
In the program $\omega$ is recomputed after every completed pair by one pass over the $2^K$ keep patterns
(Gray code; $D_{\rm node}(z)$ is the XOR of one 15-bit mask per kept block; $\min_W\min(|D\cap W|,2)$ is a table
with $2^{15}$ entries); the integer $\lfloor8192\,\omega\rfloor$ is stored, and by monotonicity the parent's value is
used for the cheap test of every child before the child is built.

### 2.5 The kernel rule

The root frame is $W_8=\{a<8\}$ (labels 0 to 13); the *outside* labels are the 16 labels $(a,b)$ with $a\ge8$
(indices 14 to 29; label 14 is $(8,0)$). A root $R$ has blocks numbered $0,\dots,K_R-1$; blocks opened later get the
numbers $K_R,K_R+1,\dots$ in the order in which they are opened.

**Rule** (option `-kernel`; in the program: `lowBlock`). Label 14 may be placed in any block, $g_0$ (a root block,
$g_0<K_R$, or the new block, $g_0=K_R$). Every later label is placed only in blocks with number $\ge\min(g_0,K_R)$.
In words: if label 14 is in the root block $g_0$, no outside label is in a root block with a smaller number; if
label 14 opens a new block, no outside label is in a root block at all.

**Lemma (kernel).** Let $N\le G_4$ be the set of elements that fix every label of the root frame. Then $|N|=16$,
$N$ acts simply transitively on the 16 outside labels, and for every partition $P$ whose restriction to the root
frame is $R$ there is $g\in N$ such that $gP$ (which has the same restriction $R$, the same value $H_4$ and the same
frame scores as a multiset) satisfies the rule.

*Proof.* Write $V=\langle1,2,4\rangle=\{0,\dots,7\}$. An element $(a,b)\mapsto(Ma,\ b+a\cdot c+s)$ fixes the labels of the
root frame iff $Ma=a$ and $a\cdot c+s=0$ for all $a\in V\setminus0$. A linear form on $V$ vanishes on a subspace of
dimension at least 2, so $s=0$ and $c\perp V$, i.e. $c\in\{0,c^*\}$ with $a\cdot c^*$ = the bit 8 of $a$; and $M$ is the
identity on $V$ with $M8=8+u$, $u\in V$ (8 choices, each invertible). For an outside label, $a=8+v$ with $v\in V$:
$g_{u,\varepsilon}(8+v,\,b)=(8+v+u,\ b+\varepsilon)$, $\varepsilon=[c=c^*]$. So $N$ is the group of the 16 translations of
$(v,b)\in V\times\mathbb F_2$, which is simply transitive on the outside labels.
Let $g\in N$. Since $g$ fixes the root labels, $gP$ restricts to $R$ on the root frame with the same numbering of the
root blocks, and the root block number $j$ of $gP$ contains exactly the $g$-images of the outside labels that the
root block number $j$ of $P$ contains. Hence the set $J$ of numbers of root blocks that contain an outside label
is the same for $P$ and $gP$. If $J=\emptyset$, all outside labels of $P$ are in new blocks: label 14 opens the block
$K_R$ and the rule holds for $P$ itself. Otherwise let $j=\min J$, choose an outside label $\ell$ in the root block
$j$ of $P$ and $g\in N$ with $g\ell=$ label 14. In $gP$ label 14 is in the root block $j$, so $g_0=j<K_R$, and no
outside label is in a root block with number $<j$; new blocks have numbers $\ge K_R>j$. So $gP$ satisfies the rule.
Value and frame scores are invariant under $G_4$ (`baseline-reproduction.md` Section 2). $\square$

(Verifier 2 gives an independent proof of the same statement in `verification2/d4list-source-check.md` 2.5, where the
rule is phrased as: the type $\min(\text{block number},K_R)$ of every later label is at least the type of label 14.)

The rule does not make the written partitions unique in their orbit (several images may satisfy it); the orbit
reduction of Section 4 takes care of that.

## 3. Completeness of the output

**Theorem.** For $L=4860-F$, the partitions written by `d4list ... L -kernel -refined -dumpgt <prefix> F`, reduced to
orbits under $G_4=\mathrm{AGL}(4,2)\times\langle\text{swap}\rangle$ (order 645,120), are exactly the orbits of
$\mathcal L_F$.

*Proof.* Everything written has $13440H_4>F$ by exact evaluation. Conversely let $13440H_4(P)>F$ and let $W^*$ be a
frame with the largest score. As in `baseline-reproduction.md` (Section 2, Symmetry, and Section 3), some $g\in G_4$
maps $W^*$ to $\{a<8\}$ and $P|_{W^*}$ to the representative $R$ of its orbit under the $d=3$ group, and by the kernel
lemma 2.5 an element that fixes the labels of the root frame brings the image into the form required by the kernel
rule, without changing its root restriction, its value or its frame scores. By 2.1,
$\frac{15}{256}N_R\ge13440H_4(P)>F$, which is the condition under which $R$ is in the root list; the program checks
against the full table that the root file contains every $d=3$ partition satisfying it. The image $P'$ is a leaf
below $R$. An ancestor of $P'$ is discarded only (i) when a completed frame exceeds $N_R$, which does not happen
for $P'$, or (ii) by the frame test or the node rule, which would give $13440H_4(P')\le F$. So $P'$ is reached,
scored exactly and written. $\square$

The proof uses: the exhaustive $d=3$ table, 2.1, (R), the lemma 2.3, the claim 2.4, the root normalisation of
`d4bb` (proof in `baseline-reproduction.md` Sections 2 and 3) and the kernel rule (2.5).

## 4. Programs and checks

- `d4list.cpp`: my `d4bb.cpp` plus the node rule (option `-refined`), an optional direct bound (`-dmask`, not used
  for the lists) and a self-check: at **every complete partition reached** the exact value is compared with the
  right side of (R) with $\omega$ in place of the expectation; a violation would be counted and printed.
- `d3canon.cpp`: root file (orbit representatives of the $d=3$ partitions with score above a threshold) by
  canonical forms. For the threshold $317/896$ its output is byte-identical to that of my earlier program
  `d3orbits` (585 orbits). Each orbit is checked to have size $2688/|\mathrm{stabiliser}|$ inside the selected range.
- `d4canon.cpp`, `d4canon2.cpp`: orbit reduction by canonical form (lexicographically smallest restricted-growth
  string among the 645,120 images) and stabiliser order; `d4canon` tries all group elements, `d4canon2` builds the
  minimum in four stages (images of the four basis vectors). On the 9,160 leaves of floor 4760 the three programs
  `d4orbits` (orbit expansion into a hash table), `d4canon` and `d4canon2` give byte-identical orbit files.

Checks of the node rule against brute force (same kernel rule, so the sets of written partitions must be equal
line by line; each line carries the value, the number of blocks, the frame sum and the 30 block indices):

| Floor $F$ ($L$) | `d4bb` (frame bound only) | `d4list -refined` | written partitions |
|---|---|---|---|
| 4780 (80) | 5,770,961,055 nodes | 44,207,086 nodes | 1,548 in both, files identical |
| 4756 (104) | stopped at task 2,746 of 43,072, not completed | 1,822,556,815 nodes | 9,160; all 9,089 partitions the brute-force run had written when it was stopped are among them, and these alone already reduce to the same 291 orbits |

At $F=4756$ the orbit list above 4760 is identical to the repository's `orb_S104.txt` (291 orbits, 23,848,160
labelled partitions, same representatives, sizes and values).

Further checks:

- `check_lists_bin.cpp`: all labelled images of my 291 orbits, generated with my own code, are as a set identical
  to the 23,848,160 keys of the binary level lists that the repository's $d=5$ engine reads (`lists_F4760.bin`).
- `check_envelope.py`: the repository's $d=4$ envelope is sound against my complete list above 4750 and equal to it
  at all 43 loss values where it exceeds 4750 (details in `literature/audit-17-48.md` Section 5.1).
- Sharded runs (`-shard M r`, Section 6): three shards at $L=104$ merge to a file byte-identical to the single-run
  list, with the same node total.
- Comparison with the solvers agent's independent enumeration at floor 4750 (its own code and pruning; it lists
  pair-free partitions only), done by the orchestrator on the two published orbit files: all 1,972 of its orbits
  are in my list with identical value, block count, orbit size and stabiliser size, and my 142 further orbits are
  exactly the ones that are not pair-free (Section 5). The orchestrator reports the same agreement for the floors
  4740 and 4736.
- **Floor 4730 against the solvers agent's enumeration, compared by me** (`d4solcmp.py`,
  `logs/d4solcmp/d4solcmp_f4730.log`; only its data file was read: `d4_f4730_orbits.txt` of
  `solvers/lists/d4_list_f4730.zip`, sha256 `645686ba…7d98`, 12,986 pair-free orbits from 64 shards). Every line
  re-derived with my code (restricted-growth string, block count, pair-freeness, exact value from the definition,
  orbit size times stabiliser order $=645{,}120$); the brute-force `d4canon` maps the 12,986 representatives to
  12,986 distinct orbits with the same orbit sizes; as sets of orbits with values and sizes, that list and the
  pair-free part of mine are **equal at the cuts 4730, 4733, 4736 and 4740** (12,986, 6,326, 5,460 and 4,185 orbits;
  3,606,367,776 labelled partitions above 4730; nothing on one side only), and the file is line for line the
  pair-free part above 4730 of `F4724.orbits_solvers_format`. This is the two-sided test of completeness for the
  pair-free orbits above 4730 that the sampled test below cannot give; it says nothing about orbits with a pair
  (not listed by the other program) and nothing below 4730.
- **Floor 4724 against the same enumeration, compared by me** (`logs/d4solcmp/d4solcmp_f4724.log`; data read:
  `d4_f4724_orbits.txt`, sha256 `ac84b2fd…9c57`, 29,751 pair-free orbits, and `leaves_all.txt`, 974,440 lines, of
  `solvers/lists/d4_list_f4724.zip`, sha256 `563053d0…e893`, a build in 128 shards). As for floor 4730: every line
  re-derived, the brute-force `d4canon` gives 29,751 distinct orbits with the same orbit sizes, and the two lists
  are **equal at the cuts 4724, 4725, 4726, 4730 and 4733** (29,751, 14,924, 14,892, 12,986 and 6,326 orbits;
  11,395,815,456 labelled partitions above 4724; nothing on one side only); the file is line for line the
  pair-free part of `F4724.orbits_solvers_format`. In addition I reduced the 974,440 raw leaves of the other
  build with my own `d4canon2` (`logs/d4solcmp/d4canon2_on_solvers_leaves_f4724.log`): 29,751 orbits, no leaf
  inconsistent with its orbit, and byte for byte the same file, so the agreement does not depend on the other
  agent's orbit reduction. That all 128 shards of that build are present was checked by its owner and the
  orchestrator, not by me. Again nothing is said about the 2,942 orbits with a pair.
- **Floor 4720 against the same enumeration, compared by me** (`logs/d4solcmp/d4solcmp_f4720.log`,
  `logs/d4solcmp/d4sol_shards_reduce_f4720.log`; data read: `d4_f4720_orbits.txt` and the cut files
  `d4_f4721_orbits.txt`, `d4_f4722_orbits.txt`, `d4_f4723_orbits.txt` of `solvers/lists/d4_list_f4720.zip`, sha256
  `5d88e31d…7ba3`, and the logs and leaf files of the 128 shard zips `solvers/shards/d4_f4720_shards_*.zip`). Every
  one of the 34,810 lines re-derived; the brute-force `d4canon` gives 34,810 distinct orbits with the same orbit
  sizes; the two lists are **equal at the cuts 4723, 4722, 4721 and 4720** (30,089, 30,179, 34,706 and 34,810
  orbits; 13,241,880,096 labelled partitions above 4720; nothing on one side only), and the four files of the
  other build are byte for byte the pair-free parts of my list above these cuts (sha256 `b61099ea…caf45`,
  `89ad833b…6207`, `86b78206…f348`, `e7129bac…e209`). From the raw output of that build (`d4sol_shards_reduce.py`):
  all 512 shards have exactly one log with a summary line, with the same task count, floor and root count, and
  every leaf file has the number of lines its log states; the 1,097,725 leaves, reduced with my own `d4canon2`,
  give 34,810 orbits with no inconsistent leaf, byte for byte the same file. So the pair-free part of the list
  above 4720 is produced by two programs with different pruning rules, written independently. Not covered: the
  3,058 orbits with a pair.
- **Sampled two-sided test of the node rule at floor 4730** (`d4sample_cmp.py`, logs in `logs/d4sample/`). The kit
  binary without `-refined` is the brute-force search (frame bound, root rule, kernel rule). At $L=130$ it has
  300,370 tasks, which contain the 84,293 tasks of the refined run (task lists written by `d4list_tasks.cpp` = kit
  source plus an option that prints them, 4 added lines, `d4list_tasks.diff`). All 723,348 partitions written by
  the complete refined run lie in 317 tasks (13 root patterns, all among the first 1,268 tasks); the task of a line
  is its first 17 block numbers. Brute force was run on three residue classes of the task number mod 20,000
  (48 tasks) and on five single tasks that hold written partitions (numbers 4, 6, 7, 9, 31): 53 tasks, 7 of the
  317, $2.2\cdot10^{10}$ nodes. It wrote 24,603 partitions, and the refined list has exactly these 24,603 lines in
  those tasks (brute force only: 0; refined only: 0), on the levels 4788, 4781, 4774, 4760, 4756.5, 4753, 4746,
  4742.5, 4739, 4735.5 and 4732. Cost: about $2.2\cdot10^8$ nodes per task, i.e. about $6.6\cdot10^{13}$ nodes
  (850 CPU-hours) for a complete brute-force run at this floor, against $1.45\cdot10^{11}$ nodes with the node rule.
  The test covers 3.4% of the written partitions and 46 tasks without any; it shares root rule, kernel rule, frame
  bound and the $d=3$ table with the refined run, so it tests the node rule of 2.4 as coded and nothing else.
- **Second reader.** Verifier 2, `verification2/d4list-source-check.md` (version 3; no error found): the proofs of
  Sections 2 and 3 re-derived; `d4list.cpp` revision 1 (sha256 `541f74e5…e17cae3d`, the source of kit version 1)
  and `d4canon2.cpp` read completely; the difference between revision 1 and revision 2 (the source of kit
  version 2, used for floor 4720) read: no line that places a label, computes a bound, discards a node, scores a
  partition or decides whether it is written is changed; the $d=3$ table and the root file reproduced with its
  own programs (the root file is complete for every $L\le142$); the lists of floors 4760, 4750, 4740 recomputed
  from the kit, byte-identical, and equal to the set its own enumeration expects; every line of the floor-4730
  and floor-4724 orbit files re-derived, and for floor 4724 the written set equal to the set its enumeration
  expects, with all 8 shards present (the search itself was not rerun there); the same tests on the floor-4720
  list with its own programs only (its Section 5.11): all 40 shards present, the merged list rebuilt from the 160
  dump files with the check sum stated here, every line of the orbit file re-derived, the written set equal to
  the set its enumeration expects (2,468,153), and the counts at the cuts 4724, 4723, 4722 and 4720 as in
  Section 5. Not read by it: `check_shards.py`, `run_shards.sh` and `finish.sh` of kit version 2 (its tests do
  not use them). As it says, these tests show that every line is correct and that no image of a listed orbit was
  lost; an orbit missing altogether would not be seen by them. Its remark
  on the text, the missing proof of the kernel rule, is answered by 2.5; its three robustness remarks on the kit
  are answered by the extra checker for version 1 and do not apply to revision 2 (Section 6).
  Earlier: the structure agent checked the proofs of Sections 2 and 3 (`structure/verification-solvers.md`
  Section 4).

## 5. Results

Units $1/13440$. `leaves reached` are complete partitions that passed all tests and were scored exactly; the refined
inequality was checked on each of them. `written` are the kernel-reduced partitions with value above the floor.

| Floor $F$ | $L$ | roots ($d=3$ orbits) | nodes | leaves reached | violations of (R) | written | orbits | labelled partitions | time |
|---|---|---|---|---|---|---|---|---|---|
| 4760 (run at $L=104$, i.e. floor 4756; written above 4760) | 104 | 358 | 1,822,556,815 | 1,272,951 | 0 | 9,160 | 291 | 23,848,160 | 99 s |
| 4750 | 110 | 589 | 4,808,605,358 | 3,757,484 | 0 | 105,557 | 2,114 | 277,208,736 | 221 s |
| 4740 | 120 | 720 | 24,782,550,109 | 23,640,009 | 0 | 207,035 | 4,451 | 788,335,776 | 1071 s |
| 4730 | 130 | 1964 | 144,578,398,099 | 149,144,780 | 0 | 723,348 | 15,268 | 4,011,264,576 | 3031 s |
| 4724 (8 shards on two machines, kit version 1) | 136 | 3360 | 424,292,693,848 | 469,372,761 | 0 | 2,214,642 | 32,693 | 12,017,472,576 | 5,716 s (sum over the shards) |
| 4720 (40 shards on 20 machines, kit version 2) | 140 | 3608 | 905,555,957,924 | 1,034,931,243 | 0 | 2,468,153 | 37,868 | 13,898,373,696 | 15,142 s (sum over the shards) |

Times are wall-clock on a 4-thread machine that was running one or two other jobs.

**Floor 4724.** This list was not made on my machine. The orchestrator ran it with the shard kit
(`literature/d4list-shard-kit.zip`, version 1; $L=136$, $M=8$; shards 0 to 2 on its machine, 3 to 7 on a helper
machine) and published the result (`literature/d4list-F4724-run.zip`) and the raw shards
(`literature/d4list-F4724-shards-orchestrator.zip`, `literature/d4list-F4724-shards-runner2.zip`: logs, dump files and
the complete table of values of every shard). I accepted it after repeating everything that can be repeated
without the search itself (`logs/d4newlist_check_F4724.log`, `logs/F4724/`): the merge with `check_shards.py` from
the two shard zips gives the same totals and a merged list with the same check sum (sha256 `6d65cdfb…cc47`,
2,214,642 lines); `d4list_check_extra.py` passes for all 8 shards, with the dump of every shard equal to its
complete table of values above the floor; `d4canon2` on the merged list reproduces both orbit files byte for byte,
and the brute-force `d4canon` on the 32,693 representatives returns the orbit file again; every value was
recomputed from the partition by separate code; the list above 4730 is exactly the first 15,268 lines. The list
has 41 levels, from 4788 down to 4724.125. The floor was chosen as 4724 because a later step needs the list above
$4724.75$; the cut used by the first runs below 4730 is 4726 (17,224 orbits, 14,892 pair-free), and there is no
value in $(4726,4726.75)$.

**Floor 4720.** Built with kit version 2 (`literature/d4list-shard-kit-v2.zip`, `d4list.cpp` revision 2; $L=140$; all
3,608 roots of the kit's root file are used). The orchestrator ran the $M=40$ shards
on 20 helper machines, two shards each; the raw shards are in `literature/d4list-F4720-shards/` (20 zips with the
logs, dump files and the complete table of values of every shard; their check sums as I unpacked them are in
`logs/F4720/shard_zips_sha256.txt`). I merged them with `finish.sh` of the kit (`literature/d4list-F4720-run.zip`,
`logs/F4720/`: 197,311 tasks, 0 violations of the refined inequality, per shard the dump equals the table of values
above the floor, no partition twice) and accepted the result with `d4newlist_check.py`
(`logs/d4newlist_check_F4720.log`): every value recomputed from the partition by separate code; the brute-force
`d4canon` on the 37,868 representatives returns the orbit file again; `d4canon2` repeated on the 2,468,153 merged
lines reproduces both orbit files; the lattice rule holds; and **the list above 4724 is exactly the first 32,693
lines, byte for byte in both formats**. That last point is more than a prefix test. The floor-4720 run repeats the
whole search of the floor-4724 run with the other revision of the program text (output and option hunks only),
another split into shards (40 instead of 8) and other machines, and returns the same list: this tests the runs
(machines, merging, the six hunks of revision 2), not the method. Shard 0 was also run on my machine: the same
node count, the same dump as a set and the same table of values as the helper machine's copy. The list has nine
new levels, from 4723.6875 down to 4720.1875. Cuts (orbits, pair-free orbits): above 4723: 33,047, 30,089; above
4722: 33,137, 30,179; above 4721: 37,764, 34,706; above 4720: 37,868, 34,810.

**What the lists below 4730 rest on.** The pair-free part of every list down to floor 4720 is the list that the
solvers agent's independent enumeration produces (Section 4: compared by me at the floors 4730, 4724 and 4720
and at the cuts in between). In addition: the proof (Sections 2 and 3), the builder as read by Verifier 2
(revision 1 completely, and its difference to revision 2), and Verifier 2's tests of the floor-4724 and
floor-4720 runs, which re-derive every line and the written set from the shards without my scripts. The orbits
with a pair (3,058 above 4720) are listed by my program only; for them the list rests on the proof, the reading
and these runs. No level-5 search uses them.

### Orbits and labelled partitions per value

Each list contains the previous one; the table gives every value once, with cumulative counts. A partition is
*pair-free* if no block contains both labels $(a,0),(a,1)$ of some $a$ (a property of the orbit).

| $13440H_4$ | orbits | labelled | pair-free orbits | pair-free labelled | cumulative orbits | cumulative labelled | cumulative pair-free orbits | cumulative pair-free labelled | first floor |
|---|---|---|---|---|---|---|---|---|---|
| 4788 | 11 | 250,880 | 11 | 250,880 | 11 | 250,880 | 11 | 250,880 | 4760 |
| 4781 | 48 | 1,320,480 | 48 | 1,320,480 | 59 | 1,571,360 | 59 | 1,571,360 | 4760 |
| 4774 | 57 | 2,856,000 | 57 | 2,856,000 | 116 | 4,427,360 | 116 | 4,427,360 | 4760 |
| 4770.5 | 15 | 1,854,720 | 15 | 1,854,720 | 131 | 6,282,080 | 131 | 6,282,080 | 4760 |
| 4768.75 | 13 | 2,419,200 | 13 | 2,419,200 | 144 | 8,701,280 | 144 | 8,701,280 | 4760 |
| 4767.875 | 11 | 685,440 | 11 | 685,440 | 155 | 9,386,720 | 155 | 9,386,720 | 4760 |
| 4767 | 69 | 8,534,400 | 69 | 8,534,400 | 224 | 17,921,120 | 224 | 17,921,120 | 4760 |
| 4765.25 | 34 | 2,499,840 | 34 | 2,499,840 | 258 | 20,420,960 | 258 | 20,420,960 | 4760 |
| 4763.5 | 33 | 3,427,200 | 33 | 3,427,200 | 291 | 23,848,160 | 291 | 23,848,160 | 4760 |
| 4760 | 480 | 43,320,256 | 338 | 35,901,376 | 771 | 67,168,416 | 629 | 59,749,536 | 4750 |
| 4756.5 | 132 | 25,643,520 | 132 | 25,643,520 | 903 | 92,811,936 | 761 | 85,393,056 | 4750 |
| 4754.75 | 1 | 80,640 | 1 | 80,640 | 904 | 92,892,576 | 762 | 85,473,696 | 4750 |
| 4753 | 1,210 | 184,316,160 | 1,210 | 184,316,160 | 2,114 | 277,208,736 | 1,972 | 269,789,856 | 4750 |
| 4749.5 | 47 | 17,740,800 | 47 | 17,740,800 | 2,161 | 294,949,536 | 2,019 | 287,530,656 | 4740 |
| 4747.75 | 2 | 161,280 | 2 | 161,280 | 2,163 | 295,110,816 | 2,021 | 287,691,936 | 4740 |
| 4746 | 2,007 | 413,683,200 | 1,883 | 393,684,480 | 4,170 | 708,794,016 | 3,904 | 681,376,416 | 4740 |
| 4744.25 | 9 | 2,046,720 | 9 | 2,046,720 | 4,179 | 710,840,736 | 3,913 | 683,423,136 | 4740 |
| 4742.5 | 269 | 77,011,200 | 269 | 77,011,200 | 4,448 | 787,851,936 | 4,182 | 760,434,336 | 4740 |
| 4741.625 | 1 | 322,560 | 1 | 322,560 | 4,449 | 788,174,496 | 4,183 | 760,756,896 | 4740 |
| 4740.75 | 2 | 161,280 | 2 | 161,280 | 4,451 | 788,335,776 | 4,185 | 760,918,176 | 4740 |
| 4739.875 | 2 | 322,560 | 2 | 322,560 | 4,453 | 788,658,336 | 4,187 | 761,240,736 | 4730 |
| 4739 | 1,225 | 357,960,960 | 1,175 | 345,058,560 | 5,678 | 1,146,619,296 | 5,362 | 1,106,299,296 | 4730 |
| 4738.125 | 4 | 698,880 | 4 | 698,880 | 5,682 | 1,147,318,176 | 5,366 | 1,106,998,176 | 4730 |
| 4737.25 | 85 | 41,852,160 | 85 | 41,852,160 | 5,767 | 1,189,170,336 | 5,451 | 1,148,850,336 | 4730 |
| 4736.375 | 9 | 3,548,160 | 9 | 3,548,160 | 5,776 | 1,192,718,496 | 5,460 | 1,152,398,496 | 4730 |
| 4735.5 | 445 | 143,619,840 | 445 | 143,619,840 | 6,221 | 1,336,338,336 | 5,905 | 1,296,018,336 | 4730 |
| 4734.625 | 2 | 645,120 | 2 | 645,120 | 6,223 | 1,336,983,456 | 5,907 | 1,296,663,456 | 4730 |
| 4733.75 | 419 | 191,681,280 | 419 | 191,681,280 | 6,642 | 1,528,664,736 | 6,326 | 1,488,344,736 | 4730 |
| 4732 | 8,143 | 2,364,784,800 | 6,177 | 2,000,208,000 | 14,785 | 3,893,449,536 | 12,503 | 3,488,552,736 | 4730 |
| 4731.5625 | 1 | 80,640 | 1 | 80,640 | 14,786 | 3,893,530,176 | 12,504 | 3,488,633,376 | 4730 |
| 4731.125 | 55 | 11,612,160 | 55 | 11,612,160 | 14,841 | 3,905,142,336 | 12,559 | 3,500,245,536 | 4730 |
| 4730.25 | 427 | 106,122,240 | 427 | 106,122,240 | 15,268 | 4,011,264,576 | 12,986 | 3,606,367,776 | 4730 |
| 4729.375 | 177 | 55,480,320 | 177 | 55,480,320 | 15,445 | 4,066,744,896 | 13,163 | 3,661,848,096 | 4724 |
| 4728.5 | 1,449 | 556,254,720 | 1,399 | 538,836,480 | 16,894 | 4,622,999,616 | 14,562 | 4,200,684,576 | 4724 |
| 4727.625 | 15 | 5,483,520 | 15 | 5,483,520 | 16,909 | 4,628,483,136 | 14,577 | 4,206,168,096 | 4724 |
| 4727.1875 | 4 | 1,612,800 | 4 | 1,612,800 | 16,913 | 4,630,095,936 | 14,581 | 4,207,780,896 | 4724 |
| 4726.75 | 311 | 113,541,120 | 311 | 113,541,120 | 17,224 | 4,743,637,056 | 14,892 | 4,321,322,016 | 4724 |
| 4725.875 | 30 | 8,064,000 | 30 | 8,064,000 | 17,254 | 4,751,701,056 | 14,922 | 4,329,386,016 | 4724 |
| 4725.4375 | 2 | 322,560 | 2 | 322,560 | 17,256 | 4,752,023,616 | 14,924 | 4,329,708,576 | 4724 |
| 4725 | 15,436 | 7,265,126,400 | 14,826 | 7,065,784,320 | 32,692 | 12,017,150,016 | 29,750 | 11,395,492,896 | 4724 |
| 4724.125 | 1 | 322,560 | 1 | 322,560 | 32,693 | 12,017,472,576 | 29,751 | 11,395,815,456 | 4724 |
| 4723.6875 | 1 | 322,560 | 1 | 322,560 | 32,694 | 12,017,795,136 | 29,752 | 11,396,138,016 | 4720 |
| 4723.25 | 353 | 143,377,920 | 337 | 140,152,320 | 33,047 | 12,161,173,056 | 30,089 | 11,536,290,336 | 4720 |
| 4722.8125 | 1 | 161,280 | 1 | 161,280 | 33,048 | 12,161,334,336 | 30,090 | 11,536,451,616 | 4720 |
| 4722.375 | 89 | 21,934,080 | 89 | 21,934,080 | 33,137 | 12,183,268,416 | 30,179 | 11,558,385,696 | 4720 |
| 4721.9375 | 2 | 645,120 | 2 | 645,120 | 33,139 | 12,183,913,536 | 30,181 | 11,559,030,816 | 4720 |
| 4721.5 | 4,616 | 1,689,246,720 | 4,516 | 1,657,635,840 | 37,755 | 13,873,160,256 | 34,697 | 13,216,666,656 | 4720 |
| 4721.0625 | 9 | 4,515,840 | 9 | 4,515,840 | 37,764 | 13,877,676,096 | 34,706 | 13,221,182,496 | 4720 |
| 4720.625 | 91 | 17,310,720 | 91 | 17,310,720 | 37,855 | 13,894,986,816 | 34,797 | 13,238,493,216 | 4720 |
| 4720.1875 | 13 | 3,386,880 | 13 | 3,386,880 | 37,868 | 13,898,373,696 | 34,810 | 13,241,880,096 | 4720 |

Totals per floor (all partitions with $13440H_4>F$):

| Floor $F$ | orbits | labelled | pair-free orbits | pair-free labelled |
|---|---|---|---|---|
| 4760 | 291 | 23,848,160 | 291 | 23,848,160 |
| 4750 | 2,114 | 277,208,736 | 1,972 | 269,789,856 |
| 4740 | 4,451 | 788,335,776 | 4,185 | 760,918,176 |
| 4730 | 15,268 | 4,011,264,576 | 12,986 | 3,606,367,776 |
| 4724 | 32,693 | 12,017,472,576 | 29,751 | 11,395,815,456 |
| 4720 | 37,868 | 13,898,373,696 | 34,810 | 13,241,880,096 |

### Orbits that are not pair-free

The lists contain every partition above the floor, pair-free or not. (A $d=5$ search needs only the pair-free
ones: by the complementary-pair lemma of `literature/summary.md`, splitting a pair never lowers the value.)
Computed with `pairfree_analysis.py` on the list at floor 4720 (`logs/pairfree_F4720.log`):

- Above 4760 every orbit is pair-free.
- At 4760 ($=17/48$) 142 of the 480 orbits (7,418,880 labelled partitions) are not pair-free. Each has exactly one
  pair $(a,0),(a,1)$ in a common block, and splitting that pair (moving $(a,1)$ into a new block) gives a pair-free
  partition of a higher level: 4781 (53 orbits), 4774 (37), 4770.5 (5), 4768.75 (7), 4767.875 (6), 4767 (16),
  4765.25 (12), 4763.5 (6). So they are partitions of the nine top levels with one pair merged, not a separate
  family.
- At 4746, 124 of the 2,007 orbits (19,998,720 labelled) are not pair-free, again with exactly one pair; splitting
  it gives level 4756.5 (52 orbits) or 4753 (72).
- At 4739, 50 of the 1,225 orbits (12,902,400 labelled) are not pair-free, with exactly one pair; splitting it gives
  level 4749.5 (14 orbits), 4746 (20) or 4742.5 (16).
- At 4732, 1,966 of the 8,143 orbits (364,576,800 labelled) are not pair-free. 1,941 have one pair; splitting it gives
  level 4760 (38 orbits), 4753 (851), 4746 (531), 4742.5 (104), 4739 (321), 4737.25 (12) or 4735.5 (84). 25 have
  two pairs; splitting both gives level 4781.
- At 4728.5, 50 of the 1,449 orbits (17,418,240 labelled) are not pair-free, with exactly one pair; splitting it
  gives level 4737.25 (18 orbits) or 4733.75 (32).
- At 4725, 610 of the 15,436 orbits (199,342,080 labelled) are not pair-free, with exactly one pair; splitting it
  gives level 4735.5 (50 orbits), 4733.75 (142), 4732 (182), 4730.25 (180) or 4728.5 (56).
- At 4723.25, 16 of the 353 orbits (3,225,600 labelled) are not pair-free, with exactly one pair; splitting it gives
  level 4731.125.
- At 4721.5, 100 of the 4,616 orbits (31,610,880 labelled) are not pair-free, with exactly one pair; splitting it
  gives level 4729.375 (80 orbits) or 4728.5 (20).
- All other levels down to 4720.1875 are pair-free.

Consistency: every value that occurs in two lists has the same number of orbits and of labelled partitions in both.

### The grid of values

For a partition with $m$ blocks, $13440H_4=448\,S/2^m$ with $S=\sum_z\max_xc_z(x)$ an integer (sum over the $2^m$
keep patterns), so the value lies in $7\cdot2^{6-m}\,\mathbb Z$: a multiple of $\frac78$ for $m\le9$, of $\frac7{16}$
for $m=10$, of $\frac7{32}$ for $m=11$, and so on. Nothing better holds in general: the list above 4720 has eight
levels off the grid $\frac78\mathbb Z$, all odd multiples of $\frac7{16}$ with 10 or 11 blocks: $4731.5625$ (one
orbit), $4727.1875$ (4), $4725.4375$ (2), $4723.6875$ (1), $4722.8125$ (1), $4721.9375$ (2), $4721.0625$ (9) and
$4720.1875$ (13) (`lattice4.py`, `logs/lattice4_F4720.log`: the rule $7\cdot2^{6-m}$ holds for all 37,868 orbits; the
largest block count in the list is 11). Consequence: a list that is complete above a floor $F$ is not automatically
complete above the next lower multiple of $\frac78$; a partition missing in between would have at least 10 blocks,
and only a run with a lower floor excludes it. (The floor-4724 list has no value in $(4729.375,4730]$, so the list
above 4730 was in fact complete above $4729.375$; that is a result of the computation, not of the grid.)

### Cost and growth

| Floor | nodes | ratio to previous floor | leaves reached | orbits | labelled partitions | wall time (4 threads) |
|---|---|---|---|---|---|---|
| 4750 | $4.81\cdot10^{9}$ | | $3.76\cdot10^{6}$ | 2,114 | $2.77\cdot10^{8}$ | 221 s |
| 4740 | $2.48\cdot10^{10}$ | 5.15 | $2.36\cdot10^{7}$ | 4,451 | $7.88\cdot10^{8}$ | 1,071 s |
| 4730 | $1.45\cdot10^{11}$ | 5.83 | $1.49\cdot10^{8}$ | 15,268 | $4.01\cdot10^{9}$ | 3,031 s |
| 4724 | $4.24\cdot10^{11}$ | 2.93 (6 units lower) | $4.69\cdot10^{8}$ | 32,693 | $1.20\cdot10^{10}$ | 5,716 s summed over 8 shards on two machines |
| 4720 | $9.06\cdot10^{11}$ | 2.13 (4 units lower) | $1.03\cdot10^{9}$ | 37,868 | $1.39\cdot10^{10}$ | 15,142 s summed over 40 shards on 20 machines |

(The 4750 and 4740 runs shared the machine with other jobs; the 4730 run had about half of it, so times are upper
estimates.) The node count grows by a factor of 5 to 6 per 10 units of floor, i.e. by about 1.2 per unit (1.18
between 4740 and 4730, 1.20 between 4730 and 4724, 1.21 between 4724 and 4720); the floor-4724 run needed about
6.4 CPU-hours, the floor-4720 run about 17 (wall time of the shards times 4 threads). Before the floor-4720 run I had
extrapolated $8.5\cdot10^{11}$ nodes for it, 6% too low. Extrapolated with 1.2 per unit from the floor-4720 run: floor
4710 about $5.6\cdot10^{12}$ nodes (about 100 CPU-hours), floor 4704 ($=7/20$) about $1.7\cdot10^{13}$ (about 300
CPU-hours). These are extrapolations, not measurements. The number of orbits does not follow such a rule: the
levels at multiples of 7 are large (15,436 orbits at 4725 against 17,256 above it; the next one is 4718), the levels
at odd multiples of 3.5 are of middle size (4,616 at 4721.5), the others are small. Floors below 4718 need a root
file with a lower threshold than the one of the kit: the program requires the root file to hold every $d=3$
partition that can be a root, which is the case for $L\le142$ (the kit binary starts at $L=141$ and $142$ and stops
with `root list incomplete` at $L=143$; the runbook's "$L\le140$" is too cautious). The enumeration itself therefore stays feasible
down to $7/20$ on a few machines; what stops being practical first is the *use* of the list in labelled form
($4\cdot10^9$ labelled partitions above 4730, $1.2\cdot10^{10}$ above 4724, $1.4\cdot10^{10}$ above 4720): a $d=5$ engine
has to work with orbits and their stabilisers below floor 4750 or so.
## 6. Files and formats

`literature/d4-lists-orbits.zip` contains, for each floor $F$ listed in Section 5:

- `F<F>.orbits_solvers_format`: one orbit per line, `N4 m orbit_size stabiliser_size canonical_rgs`, the format
  of `solvers/RUNBOOK.md` Section 6: $N4=2^{30}\,\mathbb E\max_xc_U(x)$, so $13440H_4=448\,N4/2^{30}$; $m$ = number of
  blocks; `canonical_rgs` = 30 base-36 digits, digit $i$ = block of the label with index $i=2(a-1)+b$, blocks
  numbered by first appearance; the representative is the lexicographically smallest such string among the
  645,120 images under $(a,b)\mapsto(Ma,\ b+a\cdot c+s)$; `orbit_size` $=645120/$`stabiliser_size`.
- `F<F>.orbits`: the same orbits as `N30 orbit_size rgs_0 ... rgs_29` (integers separated by blanks), the format of
  my earlier files and of the repository's `orb_S104.txt`.

Lines are sorted by value (descending), then by representative. The list for a floor contains the lists of all
higher floors. `literature/d4-lists-code-logs.zip`: `d4list.cpp`, `d4canon.cpp`, `d4canon2.cpp`, `d3canon.cpp`,
`rgs.h`, `run_lists2.sh`, `gen_d4lists_doc.py`, and the logs of all runs (`d4list_F*.log`, `d4canon_F*.log`,
`d3canon_*.log`); the sampled brute-force test (`d4sample_cmp.py`, `d4sample_tasks.py`, `d4list_tasks.cpp`,
`logs/d4sample/` with the logs and dumps of the brute-force runs; the two task lists are regenerated by
`d4list_tasks ... -tasklist FILE`); `lattice4.py`; `d4list_check_extra.py` with `logs/d4list_check_extra_test.log`;
`d4newlist_check.py` (acceptance test of a new list against the list of a higher floor: prefix, exact values by
separate code, canonical forms by the brute-force `d4canon`, pair-free files, logs of the run); `d4solcmp.py`
(comparison with a list built by another agent's program, Section 4) and `d4sol_shards_reduce.py` (the same from
that program's raw shard output); `merge4720.sh` and `logs/F4720/` (the merge of
the floor-4720 shards). The root file is regenerated by `d3canon` from the $d=3$ table (`d3table`,
`literature/baseline-code-logs.zip`).

Runs on several machines: `literature/d4list-shard-runbook.md` and `literature/d4list-shard-kit.zip` (`-shard M r`
processes the tasks with index $\equiv r\pmod M$; `check_shards.py` checks and merges). Known weaknesses of that
kit, none of which affects a published list (the lists of the floors 4760 to 4730 come from unsharded runs whose
logs, dumps and orbit reductions are in the code-logs zip; the floor-4724 list was made with this kit and was
checked in addition with the extra checker named below; the floor-4720 list was made with kit version 2): an
unrecognised option is read as the thread count; a dump file
that cannot be opened is not reported; `check_shards.py` does not see the dump threshold; and the word `exit 0`
in `progress.txt` of `run_shards.sh` is not the exit code of the program (the `$?` in that line is taken after a
`$(date)`), so only the line `elapsed` at the end of a shard's log shows that the shard ended normally (both
checkers require it). `literature/d4list-check-extra.zip` (`d4list_check_extra.py`) is to be run in addition to
`check_shards.py`: thread count, rules on, one dump file per thread, every written value above the floor, for the
25 largest values of each log as many written lines as partitions reached, and with `--values` the complete
table of values of a shard against its dump. It passes on an untouched sharded run and fails on seven tampered
copies, two of which `check_shards.py` accepts.

**Kit version 2** for new floors: `literature/d4list-shard-kit-v2.zip` with `literature/d4list-shard-kit-v2-runbook.md`.
`d4list.cpp` revision 2 is revision 1 plus six hunks (read by Verifier 2, Section 5.10 of its report) that touch only option parsing, the opening and closing of
the dump files and printing (`d4list_rev1_rev2.diff` in the kit): unknown options and dump-file errors stop the
program, the log states the dump threshold and lists every value above the floor with its count, the table of
values is written per shard; `run_shards.sh` records the real exit code; `check_shards.py` requires for every
shard that the dump equals the table of values above the floor; `finish.sh` does the steps after the run. With
revision 2 the dump of every shard at $L=96$, $M=3$ is identical to the dump made with the version 1 kit.

Commands: `./d3canon d3_scores.bin 80576 roots.txt`; `./d4list d3_scores.bin roots.txt L 4 -kernel -refined -dumpgt out F`
with $L=4860-F$; `cat out.[0-3] | sort | ./d4canon2 4 orbits_solvers_format > orbits`.
