# Source check of the d=4 list builder `d4list` (`literature/d4list-shard-kit.zip`)

Author: Verifier 2. Version 3 (2026-11-12, 14:45 UTC): adds the tests of the floor-4720 list and of the $d=4$ input of run J (5.11), one row of the table in Section 0 and one line of Section 8; nothing else is changed against version 2. Version 2 added the tests of the floor-4724 list (5.8), of the $d=4$ input of the low level-5 run (5.9) and the reading of revision 2 of the builder (5.10).
Text checked: `literature/d4-lists.md`, md5 `b08e3d1f4e90c8284e0adc3726d4d7fe` (21,258 bytes).
Kit checked: `literature/d4list-shard-kit.zip`, sha256 `7271637eca54b79b3d7f75a8ceef192a06ccda12e4f78c2dd1ec8f490f6b6548`.
Extra checker read: `literature/d4list-check-extra.zip`, sha256 `5f78eef8...615fac`.
Own programs and logs: `verification2/d4list-source-check-code.zip`. No code of another agent is used in my tests;
the kit's programs are the objects under test and their outputs are treated as data.

Labels used below: **proven** (a proof that I re-derived), **computed** (exact integer arithmetic, my own program),
**read** (source read line by line against the proof). Units: $1/13440$.

## 0. Verdict

**No error found.** The mathematics of `d4-lists.md` Sections 2 and 3 is correct, and `d4list.cpp` implements it: a
node is discarded only by a rule that is proven, every comparison is exact and on the safe side.

| Item | Verdict |
|---|---|
| Inequality (R), Lemma 2.3, Claim 2.4, node rule, Theorem of Section 3 | VERIFIED (proofs re-derived, Section 2) |
| Kernel rule for $d=4$ | VERIFIED as a statement and as code. **Gap in the text only**: `d4-lists.md` cites `literature/baseline-reproduction.md` for its proof, and that file neither states nor proves it. The proof is short; it is given in 2.5 |
| `d4list.cpp` (420 lines, sha256 `541f74e5...e17cae3d`), options `-kernel -refined -shard -dumpgt` | VERIFIED: read completely against the proof (Section 3), and tested (Section 5) |
| `rgs.h`, `d3table.cpp` | VERIFIED through the output: my own $d=3$ table is byte-identical to `d3_scores.bin` |
| `d3canon.cpp` | VERIFIED through the output: the root file `roots_80576.txt` is correct and complete for every $L\le142$ (floor $\ge4718$) |
| `d4canon2.cpp` | VERIFIED: read (2.6 gives the argument), and every line of the orbit files of floors 4760, 4750, 4740, 4730 re-derived by my own program |
| `check_shards.py`, `run_shards.sh`, `setup.sh` | read; correct for what they claim. Three robustness remarks (Section 7); the extra checker covers them to the extent stated there |
| Published orbit files `F4760`, `F4750`, `F4740` | re-computed on my machine from the kit: byte-identical; and equal, as sets of written partitions, to what a complete search must write according to my own enumeration (Section 5.4) |
| Published orbit file `F4730` | every one of its 15,268 lines is correct (value, canonical form, stabiliser, size; 5.4), and the solvers agent's input lists of floors 4733 and 4730 are exactly its pair-free part (5.7). Its **completeness** has not been reproduced by a run of mine (5.6); it is the first 15,268 lines of the floor-4724 list (5.8) |
| Published list of floor 4724 (`F4724`, 32,693 orbits) | every line correct; the written set equals the expected set (2,214,642 partitions); all 8 shards present; counts and levels as published (5.8). Not rerun by me |
| $d=4$ input of the level-5 run at $f=\frac{1172211}{248}$ (14,892 orbits) | exactly the pair-free part above 4726 of `F4724` (5.9) |
| `d4list.cpp` revision 2 (kit version 2) | difference from revision 1 read: nothing that affects the search (5.10) |
| Published list of floor 4720 (`F4720`, 37,868 orbits; built with revision 2, 40 shards) | every line correct; the written set equals the expected set (2,468,153 partitions); all 40 shards present; its first 32,693 lines are the floor-4724 list (5.11). Not rerun by me |
| $d=4$ input of run J (30,089 orbits) | exactly the pair-free part above 4723 of `F4720` (5.11) |

What the tests can and cannot show is stated in Section 6: the comparison of the written set with the expected set
only catches gross errors of the pruning rule; the direct test of the two bound quantities at sampled nodes
(Section 5.5) and the reading of the code are what the verdict on the pruning rests on.

## 1. What a run proves, and from what

Claim of a run `d4list d3_scores.bin roots_80576.txt L T -kernel -refined -dumpgt PREFIX F` with $F=4860-L$: the
written partitions, reduced to orbits under $G_4$ (order 645,120), are exactly the orbits of
$\mathcal L_F=\{P:13440\,H_4(P)>F\}$. Inputs of the proof: the exhaustive $d=3$ table; the frame average 2.1; the
refined inequality (R); Lemma 2.3; Claim 2.4; root normalisation; kernel rule.

## 2. The mathematics

Notation as in `d4-lists.md`: labels $(a,b)$, $a\in\{1,..,15\}$, $b\in\{0,1\}$, index $2(a-1)+b$; frame
$W=n^\perp\setminus\{0\}$; $N_W(P)=2^{14}\cdot14\,H_3(P|_W)$; $U$ the random set of kept labels;
$f_U(a)=\mathbf 1[(a,1)\in U]-\mathbf 1[(a,0)\in U]$, $g(x)=\sum_af_U(a)(-1)^{a\cdot x}$, so $c_U(x)=\frac12|U|+\frac12g(x)$;
$g_W$ the same sum over $a\in W$, so $c^W_U=\frac12|U_W|+\frac12g_W$ and $\mathrm{osc}_W(U)=\frac12(\max g_W-\min g_W)$.

**2.1 Frame average** $13440H_4\le\frac1{256}\sum_WN_W$: the special case of (R) without the correction term. **proven**

**2.2 Inequality (R)** (cited from `structure/notes-limits-and-solvers.md` B3). Re-derived for $m=16$:
$g_W(x)=\frac12(g(x)+g(x+n))$ for $W=n^\perp$. With $x_\pm$ a maximiser and a minimiser of $g$ and $\sum_xg(x)=0$,
$\sum_{n\ne0}[g_W(x_+)-g_W(x_-)]=\frac12[15(g(x_+)-g(x_-))-g(x_+)+g(x_-)]=7\,\mathrm{osc}(g)$. Each summand is at
most $\max g_W-\min g_W=2\,\mathrm{osc}_W(U)$, and the summand of $n_0=x_++x_-$ is zero (if $x_+=x_-$ then $g=0$ and
there is nothing to prove). So $7\,\mathrm{osc}(g)\le2\sum_W\mathrm{osc}_W(U)-2\min_W\mathrm{osc}_W(U)$. The complement
$U\mapsto U^c$ preserves the distribution and changes the sign of $g$ and of every $g_W$, so
$\mathbb E\max c_U=\frac{15}2+\frac14\mathbb E\,\mathrm{osc}(g)$ and $\mathbb E\max c^W_U=\frac72+\frac12\mathbb E\,\mathrm{osc}_W$.
With $30H_4=\mathbb E\max c_U$ and $14H_3(P|_W)=\mathbb E\max c^W_U$:
$30H_4\le2\sum_WH_3(P|_W)-\frac1{14}\mathbb E\min_W\mathrm{osc}_W$, which is (R); in units,
$13440H_4\le\frac1{256}\sum_WN_W-32\,\mathbb E\min_W\mathrm{osc}_W$. **proven**

**2.3 Lemma** $\mathrm{osc}_W(U)\ge\min(|D(U)\cap W|,2)$. Re-derived: $s=|D\cap W|\ge1$ gives $g_W\ne0$ with mean 0,
so $\mathrm{osc}_W\ge1$ (it is an integer). If $s\ge2$ and $\max g_W-\min g_W=2$, then $g_W$ takes two values $u,u+2$
(all values have the parity of $s$), mean 0 forces $u=-2p$ with $p$ the fraction of the upper value, so $p=\frac12$,
$g_W=\pm1$, mean of $g_W^2$ equal to 1; by orthonormality of the characters it is $s\ge2$. **proven**

**2.4 Claim and node rule.** The two labels of a completely placed pair lie in blocks that exist at the node, and
blocks never merge below a node; hence for every completion and every keep pattern extending $z$,
$D(U)\supseteq D_{\rm node}(z)$, and by 2.3 and monotonicity of $s\mapsto\min(s,2)$ the expectation is at least
$\omega$. The same with a descendant in place of the completion gives monotonicity of $\omega$ along a path.
Node rule: with $B_W\ge N_W(P)$ for every completion $P$ whose root frame is a best frame, (R) gives
$13440H_4(P)\le\frac1{256}(\sum_WB_W-8192\,\omega)$. **proven**

**2.5 Root normalisation and kernel rule** (the proof missing in the cited file).
Group: $(a,b)\mapsto(Ma,\ b+a\cdot c+s)$, $M\in GL(4,2)$, $c\in\mathbb F_2^4$, $s\in\mathbb F_2$; $H_4$ is invariant, and
the frame $n^\perp$ goes to the frame $(M^{-T}n)^\perp$ with the same score.

*Root normalisation.* $GL(4,2)$ is transitive on the normals, so a best frame $W^*$ of $P$ can be moved to
$W_0=\{a<8\}=8^\perp$. The stabiliser of $W_0$ acts on the 14 labels of $W_0$ by
$(a,b)\mapsto(M|_{W_0}a,\ b+a\cdot c+s)$; $M|_{W_0}$ runs through $GL(3,2)$, $c|_{W_0}$ through $\mathbb F_2^3$, $s$ through
$\mathbb F_2$, so this is the full group of the $d=3$ game (2,688 elements). Hence some image $P'$ of $P$ has $W_0$ as
a best frame and $P'|_{W_0}$ equal to the representative $R$ of its orbit in the root file. By 2.1,
$\frac{15}{256}N_R\ge13440H_4(P)>F$, i.e. $15(82944-N_R)<256L$, which is the program's condition for using the
root ($15\cdot82944=256\cdot4860$).

*Kernel.* The elements fixing all 14 labels of $W_0$ are those with $Ma=a$ for $a<8$, $M8=8+w$ ($w\in\{0,..,7\}$),
$s=0$, $c\in\{0,8\}$: 16 elements. On the 16 outside labels $(8+v,b)$, $v\in\mathbb F_2^3$, they act by
$(8+v,b)\mapsto(8+v+w,\ b+c_4)$: a simply transitive action.

*Kernel rule.* Number the blocks of a partition below root $R$ by first appearance (the root blocks are
$0..K_R-1$) and let the type of an outside label be $\min(\text{its block},K_R)$: the root block it joins, or $K_R$ if
its block contains no label of $W_0$. A kernel element $k$ fixes the root labels, so the label $k(\ell)$ has in
$kP'$ the type that $\ell$ has in $P'$. Choose an outside label $\ell_0$ of smallest type and the kernel element with
$k(\ell_0)=(8,0)$, the label of index 14. Then in $P''=kP'$: $P''|_{W_0}=R$, $W_0$ is still a best frame (the kernel
permutes the other frames), and every label of index $15..29$ has type at least the type of label 14. The program
places label 14 freely and then allows for the labels $15..29$ exactly the blocks $c\ge\min(g_0,K_R)$, $g_0$ the
block of label 14; since $c\ge\min(g_0,K_R)$ is equivalent to $\min(c,K_R)\ge\min(g_0,K_R)$, this is the rule
"type at least the type of label 14". So $P''$ is not excluded. **proven**

*Theorem of Section 3.* With 2.5: $P''$ is a leaf below $R$; an ancestor of $P''$ is discarded only by rule (i)
(a completed frame scores more than $N_R$: impossible, $W_0$ is a best frame of $P''$) or by the node test (which
would give $13440H_4(P'')\le F$). So $P''$ is reached and, having value above $F$, written. Conversely everything
written has value above $F$ by exact evaluation. **proven**

**2.6 Orbit reduction (`d4canon2`).** The image of $P$ under $g$ has at the position of $(a',b')$ the block of
$g^{-1}(a',b')=(Na',\ b'+(Na')\cdot c+s)$, $N=M^{-1}$. With $v_k=Ne_k$, $\sigma_k=s+v_k\cdot c$ and $a'=\sum\varepsilon_ke_k$:
$Na'=\bigoplus\varepsilon_kv_k$ and $(Na')\cdot c+s=\bigoplus\varepsilon_k\sigma_k+s\cdot[\#\varepsilon\text{ even}]$. The map
$(M,c,s)\mapsto(v_1..v_4,\sigma_1..\sigma_4,s)$ is a bijection onto (bases)$\times\mathbb F_2^4\times\mathbb F_2$. The entries
for $a'=1$ depend on $(v_1,\sigma_1)$; for $a'=2,3$ also on $(v_2,\sigma_2,s)$; for $a'=4..7$ also on $(v_3,\sigma_3)$;
for $a'=8..15$ also on $(v_4,\sigma_4)$. The restricted-growth prefix of length $\ell$ depends on the first $\ell$
entries only, so the smallest string is found by keeping, stage by stage, the partial choices attaining the
smallest prefix; the number of complete choices attaining the minimum is the order of the stabiliser. The
program does exactly this. A canonical string is always an image of the input, so an error here could only split
an orbit or miscount a stabiliser, never merge two orbits. **proven**, and tested line by line in 5.4.

## 3. `d4list.cpp` against the proof (read completely)

Line numbers of the kit's file.

1. **Geometry and tables** (297-336). Cover masks from $a\cdot x+b$; the 15 frames with their elements sorted; the
   start-up assertions check that the $q$-th smallest element of a frame is linear in $q$ (so position $q$ of a frame
   is a linear identification with the $d=3$ game), that every other frame meets $W_0$ in its positions 1..3, and
   that placing labels in index order fills every frame in position order. `PM[j][id]` is the maximum of the table
   over the completions of a prefix (backward recursion over the children). Correct.
2. **Roots** (339-358). A root is used iff $15(82944-N)<256L$; the number of $d=3$ partitions with this property in
   the table must equal the sum of the orbit sizes of the roots used, else the program stops. This is a count
   test: it relies on the root file having distinct orbits and right sizes, which I checked independently (5.2).
3. **Node state** (93-148). `initRoot`: the six root labels of each other frame are entered in position order;
   `fb[n]` is $\min(\texttt{PM},N_R)$; `sumB` is $N_R$ plus the 14 bounds. `place`: for the 7 frames of the new label
   the frame prefix is advanced (local block numbers by first appearance within the frame), the bound replaced;
   `over` is set iff a frame is complete with score above $N_R$ (rule (i), strict); the function reports
   `!over && sum > PRUNE + corr` with `PRUNE` $=256F$ and `corr` the parent's $\lfloor8192\omega\rfloor$. `unplace`
   restores everything `place` changed and is called by the caller in both cases.
4. **Refined correction** (168-186). After every completed pair (even number of placed labels) `refinedCorr` runs
   over all keep patterns of the $K$ blocks in Gray-code order, $D$ being the XOR of one mask per kept block (a pair
   in one block contributes 0, as it must), and sums `VAL[D]` $=\min_W\min(|D\cap W|,2)$; the stored value is
   $\lfloor8192\,S/2^K\rfloor=\lfloor8192\,\omega\rfloor$. The node is discarded iff `sumB <= PRUNE + corr`.
   Rounding: `sumB`, `PRUNE` are integers and $\lfloor8192\omega\rfloor\le8192\omega$, so the program's condition
   implies the proven one $\sum B_W-8192\omega\le256F$; never the other way. For $K>18$ the parent's value is kept,
   and the cheap test of a child uses the parent's value: both valid because $\omega$ is non-decreasing (2.4). The
   value is restored on return.
5. **Kernel rule** (200-203, 224, 246): `lo = min(g0, KR)` for labels after 14, 0 for label 14; see 2.5.
6. **Leaves** (206-221). Exact value `N30` $=2^{30}\,\mathbb E\max_xc_U$ by a Gray code over the $2^K$ keep patterns
   with 4-bit lanes (16 lanes; a lane holds at most 15, no carry: every point is covered by exactly 15 labels,
   checked at start-up by the sum of all masks). Self-check `N30*448*256 > (sumB-corr)<<30` counts a violation of (R)
   with $\omega$; written iff `N30*448 > F<<30`, i.e. $13440H_4>F$, strict and exact. All products stay below $2^{63}$.
7. **Tasks and shards** (240-275, 381). Tasks are the nodes at depth 3 below the roots, generated in a fixed order
   from the root file and $L$; a worker replays a task from the root and stops with an error if the replay is
   discarded. The replay starts with `corr = 0` instead of the root's value; because of the monotonicity of
   $\omega$ the value after the second replayed label is the same as at task generation, so the state handed to
   the search is identical. `-shard M r` takes the tasks $i\equiv r\pmod M$; the $M$ runs partition the task list.
8. **Options not used for the lists** (`-phi`, `-dmask`, `-kmax`, `-nocomp`, `-sample`, `-env`, `-eval`): read, not
   tested, not part of this verdict. With the documented command line none of them is active (the log prints
   `phi = 0 1 2 2 2 2 2 2`, depth mask `0x0`, `refined frame bound: on`, `kernel symmetry on`).

## 4. Other files of the kit

- `rgs.h`, `d3table.cpp`: build the table of all 190,899,322 partitions of the 14 labels. Checked through the
  output (5.1).
- `d3canon.cpp`: root file. Checked through the output (5.2).
- `d4canon2.cpp`: see 2.6 and 5.4.
- `setup.sh`: builds, regenerates table and root file, compares their sha256 with the kit's sums and runs floor
  4780 as a smoke test. On my machine: `SETUP OK` (table `374f617f...48ed4f8`, root file `cd30135c...d530ad`,
  44,207,086 nodes, 1,548 written).
- `run_shards.sh`: fixes the command line; the dump threshold is computed in the script as $F=4860-L$.
- `check_shards.py`: guarantees that every shard is present exactly once and finished, same $L$, floor, numbers of
  roots and tasks in all logs, refined rule on, 0 violations, line counts equal to the logs, no line twice.

## 5. Tests (all **computed**, exact; my own programs)

**5.1 The $d=3$ table.** `d3own.cpp` computes $N_{14}$ for all 190,899,322 partitions with its own enumeration and
its own ranking of restricted-growth strings. Result: file byte-identical to the kit's `d3_scores.bin`
(sha256 `374f617f...`); 77 distinct values, maximum 82,944 attained 3,920 times.

**5.2 The root file** (`rootcheck.py`, 3,608 lines). Scores against my evaluator: 0 mismatches. Every line is the
smallest restricted-growth string among its 2,688 images (own enumeration of the group): 0 violations; orbit size
$=2688/|\mathrm{stabiliser}|$: 0 violations; 3,608 distinct lines. Number of partitions per score level equal to my
table for every level $\ge80576$ (8,499,884 partitions). The largest table value below the file is 80,512, so the
file is complete for every $L$ with $256L\le15(82944-80512)$, i.e. **$L\le142$, floor $\ge4718$**. For $L=136$ (floor
4724): 7,894,412 partitions, 3,360 roots. For $L=143$ the file is incomplete (the program would refuse to run).

**5.3 Runs on my machine with the kit's binary.**

| Floor ($L$) | nodes | leaves reached | violations | written | published |
|---|---|---|---|---|---|
| 4780 (80) | 44,207,086 | 11,708 | 0 | 1,548 | equal |
| 4760 (100) | 948,894,494 | 615,566 | 0 | 9,160 | equal (the published run used $L=104$) |
| 4750 (110) | 4,808,605,358 | 3,757,484 | 0 | 105,557 | equal |
| 4740 (120) | 24,782,550,109 | 23,640,009 | 0 | 207,035 | equal |

`d4canon2` on my runs gives files byte-identical to the published `F4760`, `F4750`, `F4740` orbit files (both
formats), with 0 inconsistent leaves. Three shards at $L=80$ merge to a file byte-identical to the single run,
node total 44,207,086.

**5.4 Expected set** (`d4expect.cpp`; own generation of the 645,120 group elements from the definition; own exact
evaluation).

- `d4expect orbits`: every line of `F4760`, `F4750`, `F4740`, `F4730` (`orbits_solvers_format`): $N4$ recomputed, block count,
  the representative is the smallest restricted-growth string among all 645,120 images, the stabiliser order is
  the number of group elements fixing it, size $\times$ stabiliser $=645120$, lines pairwise different. 0 deviations
  in 291, 2,114, 4,451 and 15,268 lines (4,011,264,576 labelled partitions in the last file, as published).
  Consequence: the lines of each file are pairwise inequivalent.
- `d4expect expect`: from the orbit file alone, all images that (a) restrict on $W_0$ to a root of the file with
  $15(82944-N)<256L$, (b) have no frame scoring more than the root, (c) satisfy the kernel rule. By Section 2 a
  complete search writes exactly these. Compared as sets with the lines written by the builder:

| Floor | images passing (a) | then (c) | then (b), distinct | written | expected, not written | written, not expected |
|---|---|---|---|---|---|---|
| 4780 | 150,272 | 40,736 | 1,548 | 1,548 | 0 | 0 |
| 4760 | 389,504 | 102,760 | 9,160 | 9,160 | 0 | 0 |
| 4750 | 2,618,368 | 675,037 | 105,557 | 105,557 | 0 | 0 |
| 4740 | 4,429,632 | 1,117,833 | 207,035 | 207,035 | 0 | 0 |

  Also 0 written lines with a wrong value, a wrong block count or a frame sum different from the sum of the 15
  exact frame scores. This test confirms the symmetry rules (root pattern, kernel rule, rule (i)) and the orbit
  reduction; it says that no image of a *listed* orbit is lost. It cannot see an orbit that is missing entirely.

**5.5 The two bound quantities at sampled nodes** (`nodecheck.cpp` on a copy of `d4list.cpp` with one added print
statement; run at $L=110$, every 200,000th evaluation of the correction; 2,517 nodes with 14 to 30 labels placed).
(1) $\lfloor8192\,\omega\rfloor$ computed from the definition in 2.4 (all $2^K$ keep patterns, all 15 frames) equals
the program's value at 2,517 of 2,517 nodes. (2) The sum of the frame bounds, with each bound recomputed by brute
force over all completions of the frame's prefix in my own table, equals the program's `sumB` at 2,092 of 2,092
nodes (those with at least 24 labels placed). Together with the comparison `sumB <= PRUNE + corr` read in the
source, this is a direct test that a node is discarded exactly under the condition of 2.4.

**5.6 Floor 4730.** A run on my machine ($L=130$: 1,964 roots, 84,293 tasks) was started at low priority and stopped
after about two hours of processor time at task 10,000 of 84,293, when the floor-4724 run of the orchestrator and
runner 2 was published: that run contains the floor-4730 list as its first 15,268 lines, byte for byte (5.8). So the
completeness of `F4730` has not been reproduced by a run of mine; it has two runs of the same builder on other
machines (the original one and the floor-4724 run) and the second builder of the solvers agent. The line-by-line
test of the published `F4730` is done (5.4).

**5.7 The solvers agent's input lists derived from `F4730`** (`addon_cmp.py`). `solvers/lists/d4_lit_f4733_addon.zip`
(sha256 `f20c6462...`; list file `d22a8b5a...`, 6,326 lines) and `solvers/lists/d4_lit_f4730_addon.zip` (sha256
`56827848...`; list file `645686ba...`, 12,986 lines): each is, line by line and in the same order, the pair-free part
above its floor (4733 resp. 4730) of the literature file `F4730.orbits_solvers_format` (sha256 `99947eb0...`);
0 lines only in one of the two, all five fields identical; the 316 resp. 2,282 orbits left out are exactly the
ones that are not pair-free. So the $d=4$ input of the level-5 list runs at floors 4733 and 4730 is as complete
as `F4730` is.

**5.8 Floor 4724** (`literature/d4list-F4724-run.zip`, sha256 `5a220680...fed0`; shard zips `69c639b9...3ae2`, shards 0 to 2, and
`412ec38f...c529`, shards 3 to 7; run with the version 1 kit, i.e. the source of Section 3, $L=136$, $M=8$).

- *Shards.* All 8 residues present; every log: $L=136$, floor 4724, 3,360 roots, 125,093 tasks, kernel symmetry and
  refined rule on; dump lines = "leaves written" for every shard (275,661, 385,674, 106,472, 228,054, 227,854,
  308,026, 162,768, 520,133); the `.err` files are empty except for progress lines. The logs' 7,894,412 $d=3$
  partitions with $15\cdot\text{loss}<256L$ and 3,360 roots equal the counts from my own table and my own root count (5.2).
- *Leaves.* Rebuilt by me from the 32 dump files (concatenation, sort): 2,214,642 lines, sha256 `6d65cdfb...cc47`, the
  value stated for the unpublished merged file.
- *Line-by-line test* (`d4expect orbits`) of `F4724.orbits_solvers_format` (sha256 `6718c747...b02e`), 32,693 lines: wrong
  value 0, wrong block count 0, not the smallest of its 645,120 images 0, wrong stabiliser order 0, size $\times$
  stabiliser $\ne645120$: 0, repeated strings 0; 12,017,472,576 labelled partitions. `F4724.orbits` is the same list line
  by line (value, orbit size, block string).
- *Expected-set test* (`d4expect expect`, $L=136$, $F=4724$): 26,586,464 images with a root pattern, 6,366,913 after the
  kernel rule, 2,214,642 after "the root frame is a best frame"; expected 2,214,642 = written 2,214,642, all distinct;
  expected but not written 0; written but not expected 0; wrong value 0; frame sum or block count differing 0.
- *Counts* (own filter), all / pair-free: above 4730: 15,268 / 12,986; above 4726: 17,224 / 14,892; above 4725:
  17,256 / 14,924; above 4724: 32,693 / 29,751. 41 levels from 4788 down to $\frac{37793}{8}=4724.125$; the values do not
  increase along the file. Levels at or below 4730.25 (orbits / pair-free): 4730.25: 427 / 427; 4729.375: 177 / 177;
  4728.5: 1,449 / 1,399; 4727.625: 15 / 15; 4727.1875: 4 / 4; 4726.75: 311 / 311; 4725.875: 30 / 30; 4725.4375: 2 / 2;
  4725: 15,436 / 14,826; 4724.125: 1 / 1. No level lies in $(4726,\frac{1172211}{248}]$.
- Both `.pairfree` files equal my own pair-free filter of the two orbit files (29,751 lines). The first 15,268 lines
  of both orbit files are byte-identical to the `F4730` files tested in 5.4.

As in 5.4, these tests show that every line of the list is correct and that no image of a listed orbit was lost;
an orbit missing altogether would not be seen. Completeness rests on Sections 2 and 3, on all shards being
present, and on the reruns of 5.3.

**5.9 The $d=4$ input of the level-5 run at $f=\frac{1172211}{248}$.** `data/d4_lit_f4726_pairfree.txt` of
`solvers/lists/d4_lit_f4726_addon.zip` (zip sha256 `2fc27e0d...f145`; file `d855d7ca...1529`, 14,892 lines): byte-identical
to the first 14,892 lines of `F4724.orbits_solvers_format.pairfree`, and equal line by line to my own cut "value above
4726 and pair-free" of the full orbit file; lowest value 4726.75. The floor 4726 of this list is below $f$.

**5.10 `d4list.cpp` revision 2** (kit version 2, `literature/d4list-shard-kit-v2.zip`, sha256 `f081ee18...8f0b`; source sha256
`d87fb09d...dcdc`). Not used for the lists above. Its difference from revision 1 (28 diff lines, equal to the kit's
`d4list_rev1_rev2.diff`) was read: a hard stop if a dump file cannot be opened or written; strict parsing of the
thread count; three `printf` lines; the name of the values file; the loop that prints the table of values now runs
over every value above the dump threshold. No line that places a label, computes a bound, discards a node, scores
a partition or decides whether it is written is changed. So Section 3 holds for revision 2 as well; remarks (a),
(b), (c) of Section 7 no longer apply to it. `d4canon2.cpp`, `d3table.cpp`, `d3canon.cpp`, `rgs.h` are unchanged; the
new `check_shards.py`, `run_shards.sh`, `finish.sh` were not read.

**5.11 Floor 4720** (`literature/d4list-F4720-run.zip`, sha256 `eba47ffc...6320`; the 20 shard zips of `literature/d4list-F4720-shards/`; run with
kit version 2, i.e. revision 2 of the builder (5.10), $L=140$, 40 shards). The same tests as in 5.8, with my programs only; none of the
literature agent's scripts is used.

- *Shards.* All 40 residues present, each once (two per zip). Every log: $L=140$, floor 4720, 8,499,884 $d=3$ partitions in the table and
  in the orbit file, 3,608 roots, 197,311 tasks, kernel symmetry and refined rule on, revision 2; leaves violating the refined inequality 0
  in every shard; dump lines = "leaves written" for every shard; sum 2,468,153; nodes 905,565,837,443 in all. The `.err` files are empty
  except one that holds progress lines. The logs in the run zip are the logs of the shard zips. 8,499,884 and 3,608 are the counts of
  my own table and my own root count for every level $\ge80576$ (5.2); $L=140$ is within the range $L\le142$ for which the root file is complete.
- *Leaves.* Rebuilt by me from the 160 dump files (concatenation, sort): 2,468,153 lines, sha256 `6494ef88...0686`, the value stated for
  the merged file.
- *Line-by-line test* (`d4expect orbits`) of `F4720.orbits_solvers_format` (sha256 `8080eb54...7efa`), 37,868 lines: wrong value 0, wrong block
  count 0, not the smallest of its 645,120 images 0, wrong stabiliser order 0, size $\times$ stabiliser $\ne645120$: 0, repeated strings 0;
  13,898,373,696 labelled partitions. `F4720.orbits` is the same list line by line (value, orbit size, block string).
- *Expected-set test* (`d4expect expect`, $L=140$, $F=4720$): 30,369,680 images with a root pattern, 7,236,842 after the kernel rule,
  2,468,153 after "the root frame is a best frame"; expected 2,468,153 = written 2,468,153, all distinct; expected but not written 0;
  written but not expected 0; wrong value 0; frame sum or block count differing 0.
- *Counts* (own filter), all / pair-free: above 4730: 15,268 / 12,986; above 4726: 17,224 / 14,892; above 4725: 17,256 / 14,924; above
  4724: 32,693 / 29,751; above 4723: 33,047 / 30,089; above 4722: 33,137 / 30,179; above 4720: 37,868 / 34,810. 50 levels from 4788 down
  to $\frac{75523}{16}=4720.1875$; the values do not increase along the file. Levels below 4725 (orbits / pair-free): 4724.125: 1 / 1;
  4723.6875: 1 / 1; 4723.25: 353 / 337; 4722.8125: 1 / 1; 4722.375: 89 / 89; 4721.9375: 2 / 2; 4721.5: 4,616 / 4,516; 4721.0625: 9 / 9;
  4720.625: 91 / 91; 4720.1875: 13 / 13.
- Both pair-free files equal my own pair-free filter of the two orbit files (34,810 lines). The first 32,693 lines of both orbit files are
  byte-identical to the `F4724` files tested in 5.8.
- *The $d=4$ input of run J* (`data/d4_lit_f4723_pairfree.txt` of `solvers/lists/runJ_addon.zip`, zip sha256 `57923959...d1dd`; file sha256
  `b61099ea...caf45`, 30,089 lines): equal line by line to my own cut "value above 4723 and pair-free" of `F4720.orbits_solvers_format`, and
  byte-identical to the first 30,089 lines of the published pair-free file; lowest value 4723.25. The cut 4723 is below the floor
  $\frac{2342783}{496}=4723.3528$ of run J; the only level between the two is 4723.25, which the list contains.

As in 5.4 and 5.8: every line of the list is correct and no image of a listed orbit was lost; an orbit missing altogether would not be
seen by these tests. Completeness rests on Sections 2 and 3 (which hold for revision 2 by 5.10), on all 40 shards being present, and on
the reruns of 5.3; the list has not been rerun by me, and a second build with another program is not part of this report.
## 6. Sensitivity of the tests (controls with deliberately wrong copies, $L=100$)

| Copy | change | violations counted at leaves | written set |
|---|---|---|---|
| wrong $\varphi$ | $\varphi=(0,1,2,3,3,..)$ instead of $(0,1,2,2,..)$ | 144 | still all 9,160 |
| correction $+2048$ | 8 units too much | 2,358 | still all 9,160 |
| correction $+8192$ | 32 units too much | 504 | 504 of 9,160: 8,656 missing |
| correction $+16384$, $+32768$ | | 0 (nothing reached) | nothing written |
| `PRUNE` $+2048$ | threshold 8 units too high | 0 | still all 9,160 |

So the comparison "written set = expected set" at these floors detects only gross errors of the pruning: the
frame bound of the listed partitions lies well above their exact value, and a moderately too aggressive bound
does not lose them. The leaf self-check detects a moderately wrong correction, but not a wrong threshold. A
subtle error of the pruning would therefore show only in a test such as 5.5, in the reading of the code, or in
the comparison with a list built by a different program and pruning (the solvers agent's builder; done by others
for floors 4750 and 4740, and under way for 4730). This is why the verdict of Section 0 rests on Sections 2, 3
and 5.5, with 5.3 and 5.4 as supporting evidence.

## 7. Robustness remarks (none is an error of the method)

(a) An argument that is not a known option is read as the thread count (`atoi`); a mistyped option gives 0
threads and a log that ends normally with nothing searched. (b) If a dump file cannot be opened, the thread runs
without writing, and its leaves are neither written nor counted in `leaves written`. (c) `check_shards.py` does
not see the dump threshold; the threshold is not printed in the log (it is fixed by `run_shards.sh`).

The extra checker `d4list_check_extra.py` (read): it requires a thread count $\ge1$, kernel symmetry and refined
rule on, the shard header, one dump file per thread and no other, well-formed lines, every written value above
the floor, and, for the 25 largest values of each log, as many written lines as leaves reached. This closes (a)
and (b). For (c) it closes the case of a threshold that is too low, and of a threshold that is too high as far
as the 25 largest values of a shard reach; with `--values` (complete table of values, available only for the last
shard run in a directory) it closes it completely for that shard. What remains for the other shards is the
assumption that `run_shards.sh` was used unchanged. Two cheap ways to remove that assumption for the floor-4724
list: copy `d4_values.txt` after every shard and pass all of them to `--values`; or run my expected-set test
(5.4) on the merged result, which finds every image of a listed orbit that a shard failed to write.

## 8. Not checked

- No list below floor 4740 has been reproduced by a run on my machine (the lists of floors 4730, 4724 and 4720 are tested as files, 5.4, 5.8 and 5.11, not rerun). The scripts of kit version 2 other than `d4list.cpp` were not read; 5.11 does not use them.
- Options `-phi`, `-dmask`, `-kmax`, `-nocomp`, `-sample`, `-env`, `-eval`.
- `d3table.cpp` and `d3canon.cpp` as code (their outputs are fully checked, 5.1 and 5.2); `d4canon.cpp`,
  `d4orbits`, `check_lists_bin.cpp`, `check_envelope.py`, `pairfree_analysis.py`, `gen_d4lists_doc.py`.
- The counts of pair-free orbits and the paragraph "Orbits that are not pair-free" of Section 5 of `d4-lists.md`;
  cost extrapolations.
- The solvers agent's add-on `d4_lit_f4736` and its own lists `d4_list_f47xx.zip` (the add-ons for floors 4733 and
  4730 are compared in 5.7); that a level-5 run may use the pair-free part only (complementary-pair lemma).
- Completeness is proven for the method; for a given run it also needs the run to have been made with the
  documented command line on intact hardware. The evidence for that is the log, the checkers and a second run.
