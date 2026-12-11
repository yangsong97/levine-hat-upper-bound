# Paper, stage 4a: the proof of $\max H_4=\frac{57}{160}$ (Appendix B, Sections B.1 to B.3)

Verifier 2. Written 02:14 UTC, 19 November 2026 (clock of my machine, read before this line was written).
**No sub-agent task was used for any part of this report.** Everything in it was read, derived, programmed and run by me in this session.

**What this is.** The check of the one input that my verdict on stage 3 relied on without a report of mine: Sections B.1 to B.3 of
Appendix B, lines 30 to 194 of `aB-inputs.tex` in `paper/stage4a-appendixB.zip`. These are the four lemmas of B.1, the table of level 3,
the search $\mathcal A_4(L)$, the Proposition "Claim of the baseline reproduction, Section 3" with its proof, and Computation
"$\max H_4=\frac{57}{160}$". The rest of Appendix B is the subject of a later report.

**Labels.** *proven* = I derived the proof again, step by step. *computed* = an exact computation in integers or fractions with a program
of mine on my machine. Nothing in this report was decided by floating point. "The source" is `aB-inputs.tex` of stage 4a, and line
numbers are its lines.

## 0. Verdict

| part (line) | verdict | where |
|---|---|---|
| Lemma "Sorted-subspace lemma" (44) | **VERIFIED as a proof** | 2.1; also computed on all 464 subspaces of $\mathbb F_2^d$, $d\le5$ |
| Lemma "Hyperplane averages in units" (53) | **VERIFIED as a proof**, given Lemma L5 of Appendix A (verified in my check of stage 1) | 2.2 |
| Lemma "The group and the restrictions" (67) | **VERIFIED as a proof** | 2.3; (a), (b), (c) also computed at level 4 on the whole group |
| Lemma "The placed part" (79) | **VERIFIED as a proof** | 2.4 |
| Computation "The table of level 3" (94), part (a) | **VERIFIED by my own computation** | 3; my table program, run again today |
| the same, parts (b) and (c) | **VERIFIED by my own computation** | 3; every number, the 93 and the 3,608 orbits included |
| Definition of the search $\mathcal A_4(L)$ (133), the Proposition (144) and its proof (150 to 158) | **VERIFIED as a proof. No error and no gap.** | 4 |
| Computation "$\max H_4=\frac{57}{160}$" (124) | **VERIFIED by my own computation**: the search $\mathcal A_4(72)$, run to its end by a program that I wrote today from the definition, on my own table and my own root list | 5 |
| "there are partitions with equality", and the printed partition | **VERIFIED by my own computation** | 5.4 |

**In one sentence:** $H_4(P)\le\frac{57}{160}$ for every partition of level 4, with equality attained, is verified: the proof of the
method as a proof, and the search itself by an exhaustive computation that I made myself (61 seconds on 4 cores, after 27 seconds for
the table).

**What my verdict rests on.** (1) The Proposition, verified here. (2) Lemma L5 (A.9), Lemma O (A.10), Lemma A.7 and the definitions of
Section 2, which I verified in `paper-stage1-check.md` and read again today. (3) The assumption that my two programs, `d3own` (the table)
and `h4own` (the search), do what their text says, on a compiler and a machine that work. **Nobody but me has read these two programs.**
Against an error in them stands this: the stored logs and data of a separately written program, the literature agent's `d4bb`, have the
same number in every field that both programs print, at $L=40$, 56 and 72: roots, tasks, nodes, leaves, all 242 leaf values with their
counts, and the 832 best leaves line for line (5.3). My verdict does not rest on `d4bb`, on `d3table`, on `d3orbits` or on the second
program (`d4search`): I have not read or run any of them.

No message before the report was needed: I found no error and no gap. There are four remarks for the author (Section 8). None concerns
a statement or a proof.

## 1. What was read

- `paper/stage4a-appendixB.zip`, sha256 `ba6267f64d83ebf9ec5a30a67ff2e8b895ec0f926cf15653c622811d490dbbd6` (494,181 bytes). Members read:
  `aB-inputs.tex` (`3482c5e3a967342038a9365b69f73987eb4109056cc4489a8939bdf366ce7562`, 698 lines), lines 1 to 194 completely;
  `STAGE4A.txt` (`a608f6bb...1372`). Not read for this report: lines 195 to 698, `aB-notes.md` (three lines of it looked up), the PDF.
- **The same text as in stage 3** (computed, `diffB13.py`): I compared lines 30 to 194 with lines 30 to 193 of the stage-3 file
  (`paper/paper-src.zip`, `4e91917b...0def`). The 13 environments of B.1 to B.3 (four lemmas, their four proofs, two computations, one
  definition, the proposition, its proof) are the same character for character; in the whole file 47 of 47. The lines of B.1 to B.3 that
  changed are 110, 115, 119, 160, 171, 173, 179 to 181, 183, 184 and 192: evidence, "not covered" and provenance. This is what
  `STAGE4A.txt` says.
- What these lines cite from outside the appendix, read again today in the stage-3 source (`aA-descent.tex`, `2827d5a2...828f`;
  `s2-definitions.tex`, `2e083d7c...20fa`): the definitions of labels and covering, of $H_d$, of hyperplanes, restrictions and
  transports, of $\omega_d$ and $\beta_d$, of $G_d$, of nodes and completions; Lemma A.7 (a restriction computed at level $d$), Lemma
  A.8 (L2), Lemma A.9 (L5), Lemma A.10 (Lemma O). All of these have the verdict "verified as a proof" in `paper-stage1-check.md`
  (`ffdc40f8...e336`), rows A.7, A.8/A.9, A.10 and the list of definitions. Lemma A.5 (pair-free) and the remark after it are cited in
  B.3 only in the paragraph on the second program; the proof does not use them.
- The internal source of the Proposition, `literature/baseline-reproduction.md` (`267572ca...f275`), Sections 2 and 3: read **after** my
  own derivation, and compared. It is the same argument in 12 lines. Two differences, both named in the paper (Reformulations B.2,
  B.3): the source states the rules for "a child", the paper for every node, the root node included (see remark 4 in Section 8); and
  the paper proves the statements on the group from the definition of $G_d$, where the source argues with covering.
- `literature/baseline-code-logs.zip` (`a8ae5957a703e3bbd3dbc45156e672c6f56b4120da3b2a9f6b41c346f77c6a00`): the seven logs, the root
  file `data/d3_orbits_317plus.txt` and the data files of the run at $L=72$, **as data**. No program of this archive (`d4bb.cpp`,
  `d3table.cpp`, `d3orbits.cpp`, `rgs.h`, `check_exact.py`) was opened or run by me, before or after my runs.
- **A disclosure on independence.** On 12 November I read `d4list.cpp` completely, for `d4list-source-check.md`; by its author's
  description that program is `d4bb` with additions. So the design of that family of programs (prefix maxima, one level-3 state per
  hyperplane) was known to me when I wrote my program today. I wrote `h4own.cpp` from the Definition at line 133 and opened no file of
  another agent while writing it.

## 2. The four lemmas (proven)

**2.1 Sorted-subspace lemma.** The proof takes the reduced echelon basis $b_0,\dots,b_{r-1}$ of $W$ (highest bits $p_0<\dots<p_{r-1}$,
and $b_k$ has the bit 0 at $p_l$ for $l\ne k$). Steps checked: the bit of $w(I)=\sum_{k\in I}b_k$ at $p_k$ is 1 iff $k\in I$ (only $b_k$ has
this bit); for $I\ne J$ and $k$ the largest index in exactly one of them, the bits above $p_k$ come from the $b_l$ with $l>k$, which are
the same for $I$ and $J$, and at $p_k$ the two differ; so the order of the $w(I)$ is the order of the integers $\sum_{k\in I}2^k$. Hence
$w_i=w(\text{bits of }i)$, $b_k=w_{2^k}$, $w_i+w_j=w_{i\oplus j}$, $w_i\cdot x=i\cdot\psi(x)$; $\psi$ is linear, and onto because the $b_k$
are independent. For a hyperplane, $\psi(x)=0$ iff $x$ is orthogonal to all of $T_n$, iff $x\in\langle n\rangle$; so $\psi$ induces a
linear bijection $\mathbb F^d/\langle n\rangle\to\mathbb F^{d-1}$, a transport in the sense of Definition "Hyperplanes and restrictions",
and the label $(w_i,b)$, the function $x\mapsto(-1)^{w_i\cdot x+b}=(-1)^{i\cdot\psi(x)+b}$, becomes the label $(i,b)$. The last sentence
(the labels of $T_n$ in the order of their indices are the labels of level $d-1$ in the order of their indices) follows because the
index $2(a-1)+b$ is increasing in $(a,b)$ and $i\mapsto w_i$ is increasing. Complete.
*Computed* (`lemmas_check.py`): for every linear subspace of $\mathbb F_2^d$, $d=1,\dots,5$ (464 subspaces, 56 hyperplanes): all
statements of the lemma hold, 0 failures.

**2.2 Hyperplane averages in units.** Lemma L5 for $d=4$ reads $H_4(P)\le\frac1{15}\sum_TH_3(P|_T)-\beta_4\,\omega_4(P)$ with
$\beta_4=\frac1{2\cdot15\cdot14}=\frac1{420}$. Multiplied by 13440: $\frac{13440}{15}\cdot\frac{N_n}{14\cdot2^{14}}=\frac{N_n}{256}$ and
$13440\,\beta_4=32$; $\omega_4\ge0$ gives the second inequality. For $d=5$: $\beta_5=\frac1{1860}$, $31\cdot13440\,\beta_5=224$. Also
recomputed: $h=448\,\widetilde N/2^{30}$; $13440\,H_3=\frac{15}{256}N$; $N$ and $\widetilde N$ are integers (an average over at most $2^n$
equally likely choices of an integer, times $2^n$). Complete, given L5.
*Computed, as a test and not as a proof* (`l5_test.py`, with my evaluator `ev` of 12 November): the inequality with the term
$32\,\omega_4$ on the 832 best leaves and on 3,000 random partitions: 0 violations; equality on all 832 best leaves. And inside the search
(5.1): $7\widetilde N\le2^{16}\sum_nN_n$ at every one of the 16,671,664 leaves of the run at $L=72$: 0 violations.

**2.3 The group and the restrictions.** (a) With $T=T_w$: $L(T)=T_{w'}$, $w'=(L^{\mathsf T})^{-1}w$, because $(La)\cdot w'=a\cdot w$. From
$g(a,b)=(La,b+u\cdot a+s)$ I computed again $g(l)=(-1)^s\,l\circ\varphi$ with $\varphi(x)=L^{\mathsf T}x+u$: $a\cdot(L^{\mathsf T}x+u)+b=(La)\cdot
x+u\cdot a+b$. Then $\varphi(x+w')=\varphi(x)+w$, so $\varphi$ induces an affine bijection of the quotients; with transports $\lambda$,
$\lambda'$ the image of the level-$(d-1)$ label $l\circ\lambda^{-1}$ is $(-1)^s(l\circ\lambda^{-1})\circ(\lambda\bar\varphi\lambda'^{-1})$, and
$\lambda\bar\varphi\lambda'^{-1}$ is an affine bijection of $\mathbb F^{d-1}$: the action of an element of $G_{d-1}$ by Lemma O (a). So
$(gP)|_{L(T)}$ is an image of $P|_T$ under $G_{d-1}$, the values are equal by Lemma O (c), and $T\mapsto L(T)$ is a bijection of the
hyperplanes, which gives the statement on the family of values. (b) $(L^{\mathsf T})^{-1}$ runs through all linear bijections. (c) $g$
maps $T^*$ to itself iff $L(V)=V$; on the labels of $T^*$ it is then $(a,b)\mapsto(L|_Va,\ b+u|_V\cdot a+s)$, and every $(L_0,u_0,s)$
occurs (extend by $Le=e$). Complete.
*Computed* (`lemmas_check.py`): $|GL(4,2)|=20{,}160$; for all $20{,}160\times15$ pairs $(L,w)$, $L(T_w)$ is the hyperplane $T_{w'}$ with
$(La)\cdot w'=a\cdot w$ for all $a$; the images of $T_8$ are all 15 hyperplanes; the elements of $G_4$ with $L(T_8)=T_8$ are 43,008 (1,344
linear parts), and the permutations that they induce on the 14 root labels are 2,688, the same set as $G_3$ built from its definition.

**2.4 The placed part.** By the definition of a completion two placed labels lie in one block of $P$ iff they lie in one block of $N$;
so each block of $N$ lies in one block of $P$ and different blocks of $N$ in different blocks of $P$; the keep bits of different blocks
of $P$ are independent and fair. Complete. (The proof of the Proposition uses only its first sentence.)

## 3. The table of level 3 (computed)

- **(a)** My program `d3own.cpp` (written on 12 November for `d4list-source-check.md`; in `d4list-source-check-code.zip`) enumerates
  every partition of the 14 labels as a block string and computes $N(Q)$ from the definition: the sum, over all choices of kept blocks,
  of the largest number of kept labels that cover a point, times $2^{14-k}$. Nothing is pruned. **Run again today: 27 seconds; the file
  has sha256 `374f617f3049467e2fd76075a1f79c9fe1eb76b4921000877e161139348ed4f8`**, the same as my file of 12 November, which by
  `d4list-source-check.md`, Section 5.1, is byte for byte the file `d3_scores.bin` of the literature agent's kit. It is the hash that the
  paper gives for the table (line 119). The program checks that every entry was written (190,899,322 partitions, 0 unset) and that
  each of its 203 tasks wrote the number of entries that it must.
- **(b), (c)** from this table, by `h4own` (the lines `TABLE` of every log): 190,899,322 entries; 77 different values; largest 82944,
  on 3,920 partitions; smallest 57344; $N\ge81920$: 181,104 partitions; largest entry below 81920: 81664; $N\ge80576$: 8,499,884
  partitions; largest entry below 80576: 80512. The levels from the top: 82944 (3,920), 82432 (16,128), 82176 (1,344), 81920
  (159,712), 81664 (75,264): the numbers of line 110.
- **The orbits.** `h4own` builds $G_3$ from the definition (2,688 different permutations of the 14 labels) and goes through the
  partitions with the root condition in lexicographic order; a partition that lies in no orbit found so far is a representative, and
  all its 2,688 images are formed. Checked in the program: every image has the same $N$ (0 with another $N$); the orbits are disjoint;
  every orbit size divides 2,688; the sizes add up to the number of partitions with the condition. Result: **93 orbits** for $N\ge81920$
  (181,104 partitions; logs of $L=72$), and **3,608 orbits** for $N\ge80576$ (8,499,884 partitions; `roots_L139.log`, the root
  condition for $L=139$ is $N\ge80576$). Also 13 orbits (20,048 partitions) for $L=40$ and 14 (21,392) for $L=56$.
- **The root files.** My 93 representatives (the smallest block string of each orbit, with $N$ and the orbit size) are, as a set of
  lines, **the first 93 lines of `data/d3_orbits_317plus.txt`**, the root file of the run of `d4bb`; lines 94 to 585 of that file have
  $N\le81664$. My 3,608 representatives are the 3,608 lines of `roots_80576.txt` (sha256 `cd30135c...30ad`) of the list builder, with
  $N$ and size. So the root list of the run at $L=72$ contains exactly one representative of every orbit that the Definition asks for:
  this is now computed by a second agent from the group, where lines 115 and 180 say that it rested on the literature agent's programs.
- The paragraph "How the table is used" (prefix maxima decrease along a path; $\mathrm{PM}(Q)=N(Q)$ for a partition): immediate.

## 4. The Proposition (proven)

**Statement.** If $\mathcal A_4(L)$ ends, every partition $P$ of level 4 has $h(P)\le\max(4860-L,\ \text{largest value of a leaf})$.
The inputs of the search are part of its definition: the table with its prefix maxima, and a list with a representative of every
$G_3$-orbit of the partitions $R$ with $15(82944-N(R))<256L$.

**The proof, as I derived it again.**
1. $N^*=\max_nN_n(P)$. If $15(82944-N^*)\ge256L$: $\sum_nN_n\le15N^*\le15\cdot82944-256L=256(4860-L)$, and Lemma "Hyperplane
   averages" (a) gives $h(P)\le4860-L$. (This is arithmetic; it does not use that 82944 is the maximum of the table.)
2. Otherwise. Step 1: Lemma "group" (b) gives $g_1$ with $L(T)=T_8$ for a hyperplane $T$ with $N(P|_T)=N^*$; by (a) the 15 numbers
   $N_n$ of $P_1=g_1P$ are those of $P$ in another order, and $N_8(P_1)=N^*$. Step 2: the standard transport of $T_8$ is the identity on
   the labels (Sorted-subspace lemma with $w_i=i$), so $P_1|_{T_8}$ is a partition of level 3 with $N=N^*$; it satisfies the root
   condition, so the list holds an equivalent $R$, with $N(R)=N^*$ (Lemma O); by (c) some $g_2$ fixes $T_8$ and carries $P_1|_{T_8}$ to
   $R$; $P'=g_2P_1$ restricts on $T_8$ to $R$ itself, so it is a completion of the root node of $R$; again the $N_n$ are permuted, so
   $N_n(P')\le N(R)$ for all $n$; $h(P')=h(P)$.
3. The path of $P'$: at each step the next outside label goes into the block that it has in $P'$, which is an existing block of the
   node or a new one, so the path consists of children in the sense of the Definition. Rule (i) discards no node of the path: a
   hyperplane all of whose labels are placed has at the node the blocks that it has in $P'$, so its $N_n$ is $N_n(P')\le N(R)$. At every
   node of the path $B_n\ge N_n(P')$: the placed labels of $T_n$ are, under the standard transport, the first labels of level 3 (point
   (a) below), and $P'|_{T_n}$ is a completion of that node of level 3. So if rule (ii) discards a node of the path:
   $\sum_nN_n(P')\le N(R)+\sum_{n\ne8}\min(B_n,N(R))\le256(4860-L)$ and $h(P)\le4860-L$. If no node is discarded, $P'$ is a leaf.

**Points that I examined closely.**
- (a) *The order of the labels* (Definition, item (2)). For $n\ne8$, $T_n\cap T_8$ is a subspace of dimension 2 without 0: three
  directions below 8; the other four directions of $T_n$ are at least 8. The search places the labels in the order of their indices;
  so at every node the placed labels of $T_n$ are a first segment in the order of the indices of level 4, which by the Sorted-subspace
  lemma is the order of the indices of level 3. The prefix maximum is therefore defined for it. (My program asserts this order for all
  14 hyperplanes and all 16 outside labels.)
- (b) *The root list may hold more than one representative of an orbit, or further partitions*: the proof uses only that it holds
  one for every orbit with the condition.
- (c) *Partitions that are not pair-free*: the search places every label into every block and into a new block; nothing in the proof
  uses pair-freeness.
- (d) *What the Proposition does not say*: a normalised partition with $h$ equal to $4860-L$ may be discarded by rule (ii) (the rule
  has "$\le$"). So at $L=72$, where $4860-L=4788$ is the maximum itself, the Proposition gives the bound, and that the leaves with the
  value 4788 attain it; it does not give that these leaves represent all optimal partitions. See Section 6 and remark 3.
- (e) *"If it ends"*: the conclusion is conditional on the inputs being as the Definition says. For the computation these are part (a)
  of the table and the root list (Section 3).

**From the Proposition to Computation "$\max H_4$"** (line 162): with $L=72$, $h(P)\le\max(4788,\text{best leaf})$, and the best leaf has
$\widetilde N=11{,}475{,}615{,}744=4788\cdot2^{30}/448$, that is $h=4788$ and $H_4=\frac{4788}{13440}=\frac{57}{160}$. For $L=72$ the root
condition $15(82944-N)<18432$ is $N>81715.2$, and since the table has no entry from 81665 to 81919 (computed), it is $N\ge81920$. Right.

## 5. The search, by my own program (computed)

**5.1 The program** `h4own.cpp` (219 lines, written today). It reads my table; computes the prefix maximum of every one of the
223,578,344 nodes of level 3 (all block strings of the lengths 0 to 14) and the rank of the first child of each; builds the root list
as in Section 3; and runs the search of the Definition: root labels in the blocks of $R$; rule (ii) tested at the root node; the 16
outside labels in the order of their indices, each into every existing block and into a new block; for each of the 14 hyperplanes
$T_n$, $n\ne8$, the level-3 node of its placed labels, kept as the rank of a block string; rule (i) when a hyperplane gets its last
label; rule (ii) at every child; at a complete partition $\widetilde N$ from the definition (all $2^K$ sets of kept blocks, the maximum
over the 16 points). At its start it asserts the facts of the geometry that it uses: each $T_n$ has 7 directions, the three smallest
below 8; $w_i+w_j=w_{i\oplus j}$; every outside direction lies in exactly 7 hyperplanes other than $T_8$; the labels of each hyperplane
arrive in the order of level 3. Its counters must add up (children generated = discarded by (i) + discarded by (ii) + kept; kept after
16 labels = leaves; all tasks done), else it stops. Two checks at the leaves: the hyperplane average ($7\widetilde N\le2^{16}\sum_nN_n$) at
every leaf; and, at every 1,024th leaf of a thread and at every leaf with $h\ge4788$, the 15 numbers $N_n$ computed again from the
definition as maxima over the 16 points of level 4, without table and without transport, and compared with the table values.
*Integers:* $\widetilde N\le30\cdot2^{30}<2^{35}$ and all counters in 64 bits; cover counts at most 30 in 8 bits; ranks below $2^{28}$ in
32 bits; no floating point in the program. *Degenerate inputs:* a thread count below 1, an $L$ that is not an integer from 0 to 4860, a
table that has not exactly 190,899,322 entries, an incomplete line of a root file are refused with a non-zero exit status; the line
`RESULT` is printed only after the check that all tasks were done. Tested (`degenerate.log`, 19 cases: thread counts 0, $-1$, not a
number; four bad values of $L$; an empty, a short and a missing table; a root file that is cut, empty, missing, lacks a root, has a root
twice, has a wrong orbit size or a wrong value): each is refused, exit status 1 or 2, no line `RESULT`. $L=0$ ends with the true line
"no leaf: $h\le4860$".

**5.2 The runs** (4 threads; table sha256 `374f617f...d4f8`; own roots).

| $L$ | $4860-L$ | roots | root nodes discarded | tasks | children generated | discarded by (i) | by (ii) | leaves | different $\widetilde N$ | best leaf $h$, on leaves | most blocks at a leaf | time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 40 | 4820 | 13 | 0 | 2,699 | 17,984,631 | 1,011 | 15,505,822 | 6,728 | 8 | 4788, 320 | 8 | 6 s |
| 56 | 4804 | 14 | 0 | 3,285 | 343,525,627 | 95,288 | 298,167,151 | 530,680 | 76 | 4788, 832 | 11 | 8 s |
| **72** | **4788** | **93** | 0 | 19,953 | **6,791,056,166** | 9,057,802 | 5,926,748,016 | **16,671,664** | 242 | **4788, 832** | 13 | 61 s |
| 73 | 4787 | 93 | 0 | 20,012 | 8,292,754,224 | 12,141,015 | 7,237,624,780 | 20,959,072 | 258 | 4788, 832 | 13 | about 95 s (3 threads) |

In every run: leaves against the hyperplane average 0; leaves with the 15 $N_n$ recomputed 324, 1,347, 17,110, 21,297, different from
the table 0. The result line of the run at $L=72$: "the search ended; by the proposition every partition of level 4 has
$h\le\max(4860-L,\text{best leaf})=4788$". Of each time about 5 seconds are the reading of the table and the prefix maxima (an estimate, from the run at $L=40$).
A fifth run at $L=72$ took as roots the first 93 lines of the literature agent's file, after the program had checked that they are
exactly one representative of each of my 93 orbits, with my $N$ and my sizes: every number and every value count as in the run with
my own roots.

**5.3 Against the stored logs and data of `d4bb`** (`compare_lit.py`; the logs were read as data). At $L=40$, 56 and 72 the logs
`logs/d4_L40.log`, `d4_L56.log`, `d4_L72.log` and my runs agree in every field that both print: the partitions of level 3 with the root
condition (20,048; 21,392; 181,104), the roots (13; 14; 93), the tasks (2,699; 3,285; 19,953), the nodes, which that log calls
"placements tried" and which are my children generated (17,984,631; 343,525,627; 6,791,056,166), the leaves (6,728; 530,680;
16,671,664), the number of different values (8; 76; 242), the best leaf, and every value with its count that the logs print (8, 25 and
25 values). At $L=72$ in addition: all 242 values with their counts (`data/d4_L72_env.txt.values`) are mine, and the 832 lines of
`data/d4_L72_top.0` to `.3` (each with $\widetilde N$, the number of blocks, the sum of the 15 $N_n$ and the block string) are my 832 best
leaves, line for line. These are the numbers that lines 160 and 171 of the source give for the three runs; I compared those lines with
the logs as well (and the fields "threads 4", and for the run with the kernel rule 7,840 tasks, 1,265,421,661 nodes, 3,612,910 leaves,
242 values): as the source says.
What this agreement is: two programs, written separately by two agents from the same description, visit the same number of nodes
and reach the same leaves with the same values. It is evidence for the program assumption of each of them. It is not a proof of
either, and both authors are sessions of one model; see also the disclosure in Section 1.

**5.4 Further tests of my program, and the equality.**
- The printed partition `010102010323010414140414040414` (`printed.py`): 5 blocks, pair-free; $H_4=\frac{57}{160}$ by my evaluator `ev`
  and by the definition in plain Python with fractions; its $N_n$ are twelve times 82944 and three times 79872, sum $256\cdot4824$;
  $\omega_4=\frac98$; so $4824-32\cdot\frac98=4788$: equality in the hyperplane average.
- The 832 best leaves evaluated with `ev` (other code than the search): $H_4=\frac{57}{160}$ on all, the number of blocks and
  $\widetilde N$ as the search has them; 768 have 5 blocks and 64 have 6; all 832 are pair-free.
- A test of completeness that uses no code of the search (`planted.cpp`): all partitions in the $G_4$-orbits of the 832 leaves were
  formed (250,880); among them those were selected whose restriction to the root labels is one of the 93 root strings and that have
  no hyperplane above the root hyperplane ($N_n$ from the definition). By the proof each of these must be a leaf of the run at $L=73$.
  Selected: 832, and they are exactly the 832 leaves. (The test covers the optimal orbits only.)

**5.5 What an exhaustive recomputation costs.** It was done: 27 seconds for the table and 61 seconds for the search at $L=72$ on 4
cores; the tables of the search take 1.03 GB of memory ($4\cdot(223{,}578{,}344+32{,}679{,}022)$ bytes).

## 6. Beyond the statement: all optimal partitions (computed)

At $L=73$ the bound $4860-L=4787$ is below the maximum, so by the Proposition (its proof gives: every partition with $h>4860-L$ is
$G_4$-equivalent to a leaf) the leaves with $h=4788$ represent **all** optimal partitions. The run at $L=73$ has the same 832 best leaves
as the run at $L=72$. Under $G_4$ (645,120 elements, built from the definition; `orb4.cpp`) they lie in **11 orbits with 250,880
partitions**: three orbits of 40,320, six of 20,160, one of 6,720 and one of 2,240; all pair-free. The smallest block string of the
first orbit is the printed partition. So the sentence quoted from the status board in line 168 ("832 optimal leaves of the search,
which are representatives after the root normalisation; the optimal partitions are 250,880, in 11 orbits") is confirmed by my own
computation.

## 7. The sentences of B.1 to B.3 about my reports

| line | sentence | verdict |
|---|---|---|
| 112 | my table program, "with its own enumeration and its own ranking of restricted-growth strings"; byte-identical; 77 values; maximum on 3,920 | right (`d4list-source-check.md`, 5.1) |
| 114 | my tests of the root file with 3,608 lines | right (the same report, 5.2) |
| 115 | "the table of the runs is the file that Verifier 2's program gives byte for byte" | right; confirmed again today |
| 170 | I re-derived the proofs of the list builder, "VERIFIED (proofs re-derived, Section 2)" | right, the words are in the verdict table of that report; from today there is also this report on the proof itself |
| 174 | I recomputed the lists at 4760, 4750, 4740, byte-identical, after reading the program completely | right |
| 179 | `d4list`, which I read completely | right |
| 180 | "The reports of Verifier 2 on a root file are on the file of the list builder with 3,608 lines, which is another file" | right until today; Section 3 of this report is on the 93 roots of the run |
| 184 | my audit of the overview did not examine this input; what the words "except that the cited reports exist" mean | right, as in `overview-audit-note.md`, version 3, Section 12, point 1 |
| 192 | the hashes of `d4list-source-check.md` (`4073eed7...00c5`), `overview-audit.md` (`abdb089f...ce30`), `overview-audit-note.md` version 3 (`7e80d2a0...e684`); "Section 7 (cell 24) and Section 12 (point 1)" | right (hashes recomputed; cell 24 is in Section 7 of the note) |

## 8. Remarks for the author (no statement and no proof is concerned)

1. Lines 115 and 180 say that the root file of the run at $L=72$ and the count of 93 orbits rest on the literature agent's programs
   only. Section 3 of this report computes both from the group with a program of mine: 93 orbits, 181,104 partitions, and my
   representatives are the 93 lines of the file.
2. Lines 170 and 178 say that no second agent has reported on the proof itself, and line 179 that no second agent has read `d4bb.cpp`
   as an implementation of the search. The first is answered by this report. The second stays true: I have not read `d4bb.cpp`; what I
   bring is a second program with the same numbers.
3. Line 168, the quotation from the status board. That the 832 leaves represent all optimal partitions does not follow from the run at
   $L=72$ and the Proposition, because a normalised partition with $h$ exactly 4788 could be discarded by rule (ii) (point (d) of
   Section 4). The paper supports the count of 250,880 by the lists (line 174), which is sound. By my run at $L=73$ the same 832 leaves
   appear, so the sentence is true; a clause could say on which run or list it rests.
4. Reformulation B.3 (the rules are stated for every node, the root node included; the source says "a child"). In my runs at $L=40$,
   56, 72 and 73 no root node is discarded by rule (ii) (computed), so both readings give the same search and the same numbers.

## 9. What I relied on without checking, and what was not checked

- *Relied on:* my check of stage 1 for Lemma A.7, A.8, A.9 (L5), A.10 (Lemma O) and the definitions of Section 2 (read again today, not
  derived again); the compiler (g++ 13.3.0, `-O3 -march=native -fopenmp`) and the machine; my own programs, which no one else has read.
  The two programs of 12 November that I used again (`d3own`, `ev`) were not read again today.
- *Not read, not run:* every program of the literature agent (`d4bb.cpp`, `d3table.cpp`, `d3orbits.cpp`, `rgs.h`, `check_exact.py`); so
  I say nothing on the program assumption for `d4bb` beyond the agreement of Section 5.3. The second program `d4search`, its rerun and
  the paragraphs on them (lines 164, 173, 183) and [GAP 2]. The audits of integer ranges and the second readings cited in lines 110,
  115, 171, 179 to 181. The computation of the reader named in line 186 (my Section 3 gives its item (1) independently). The record of
  the outside repository.
- *Of the logs of the literature agent* I compared the fields named in 5.3 and read `logs/check_exact.log` ("all dumped optimal leaves
  equal 57/160 exactly 832 leaves, mismatches 0"); the logs `d3table.log` and `d3orbits.log` were read, and their numbers of line 110
  are in them.
- *Provenance paragraphs* (lines 88 to 90, 118 to 120, 191 to 193): only the hashes named in this report were recomputed.
- *A limit of the tests of my program:* the completeness test of 5.4 covers the orbits of the optimal partitions; for the rest of the
  search tree the evidence is the agreement of the node and leaf counts with `d4bb` at three values of $L$.
- Lines 195 to 698 of the appendix: not part of this report.

## 10. Files

`verification2/paper-stage4a-check.zip` (sha256 in my message): the programs `h4own.cpp`, `h4roots.cpp` (the same with one added line,
to stop after the root list), `orb4.cpp`, `planted.cpp`, `d3own.cpp`, `ev.cpp`; the scripts `lemmas_check.py`, `l5_test.py`,
`printed.py`, `compare_lit.py`, `diffB13.py`; every log; for each run its root list, its list of values with counts and its best
leaves; `BUILD.txt` with the compiler, the commands, the times and the sha256 of sources, binaries and table. The table itself
(763,597,288 bytes) is not in the zip; `d3own` makes it in 27 seconds.
