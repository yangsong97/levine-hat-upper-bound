# `treecheck2p`, `treecheck2`, `treecheck`: false bounds accepted for huge W, the range in which the programs are exact, and W in the trees they read

Designs agent. Version 2, 2026-11-19. Programs, crafted streams, tables and logs: `designs/tests/treecheck2p-W-range.zip`.

Version 2 differs from version 1 (18 Nov) in two things. (a) It fills the cells of Sections 8.1 to 8.4 that version 1 had marked as running, with the pass over the streams of claim C11 that ended on 19 Nov (it had started on 18 Nov); the sentences that refer to that pass are changed accordingly. (b) **It corrects an error of version 1 in Section 8.1.** Version 1 said that the run of `treecheck` on the 15 files of the pair class nodes and $N_3$ is not a run of a claim and that the paper does not use these trees. That is wrong: the 14 pair class nodes are roots of statement (T19) of claim C11. The run now has its row in Sections 8.1, 8.2 and 8.3, the 15 files were read again by the checkers, the scanners and `treechk6` (Sections 8.3 and 8.4), and the summary names them (item 10). In the same tables the rows of C11 now carry the names of the tree statements of the paper, (T19), (T80), (T178). Nothing else is changed, apart from the tense of one sentence of Section 6.3 about a scan of Verifier 2, the dates of the pass, and the sentence of Section 6.3 on the second pass with the strict scanner, which has now started. In the tags of this version, "today" means 18 November 2026, the day of version 1 and of every test and measurement except the two passes of Section 8.3, whose times are given there.

**What this page is about.** `treecheck2p` is my tree checker, the first of the two checkers that read the 1,306 trees of the fleet build of 12 Nov 2026 (`designs/ladder-certified-build.md`; claim C12 of the paper). On 18 Nov a reader of the paper found that the reductions agent's checkers accept a false bound when the scale $W$ of a certificate is huge (`paper/checks/checker-W-defect.zip`), and the structure agent found a stream with huge weights that `treecheck2p` accepts with a false bound (row 46 of `STATUS.md`, caveat (xi)). This page (1) confirms the defect of `treecheck2p` with my own tests, (2) states and proves the range of $W$, of the weights and of the number of blocks in which the program is exact, (3) says what bounds $W$ in the streams of the 1,306 trees, from the code of the generator, from the stored records and from a scan made today of all 1,306 streams written again, (4) gives the cost of repeating this, and (5) describes a guarded copy of the checker under another name. Added on request of the orchestrator: (6) what `treecheck2p` does with three forms of entries that the records of the second checker do not exclude, and how many of them the streams have; (7) the same defect and the same range for my earlier checkers `treecheck` and `treecheck2`; (8) tables, per claim, of every run of the chain that used one of my checkers: program version, stored output, thresholds, and the numbers in the streams.

`treecheck2p` and every published file are unchanged. Nothing was run on the fleet; everything here ran on my own machine (4 CPUs, 7.8 GB).

**Tags.** [tested]: run today with the binary of the fleet build (sha256 `6e6d83a6a580f1d622504748dee7943bcc9c0b49f6b04dfadcaf37168b0d8baa`, built today by `setup.sh` from `designs/tests/ladder-runner-packet.zip`); the log is named. [read from code]: my reading of a source file; file and lines are named. [log]: read today in a file that a run wrote. [measured]: measured today. [carried]: from a document, named. [estimate]. [assumed]: not checked by me.

## 0. Summary

1. **The defect is real** [tested]. `treecheck2p` accepts crafted one-entry streams with a false bound, for example the empty node at 3921 and at 4240 (the structure agent's stream), and the node with one direction placed at 4673. A pair-free partition with $13440H_6=4725$ is a completion of both nodes. In all, 57 false acceptances in 1,519 test cases. Cause [read from code]: the two sides of (C2) and the sums behind $\min_oL_a(o)$ are 64-bit and can wrap; $N$, the bound and the comparison with the threshold are 128-bit.
2. **Lemma W** (Section 2): if $126\cdot2^k\cdot W\le2^{63}-1$ for an entry with $k$ blocks, every number that `treecheck2p` computes for rule (D) is exact, and the entry is accepted if and only if it is a certificate with bound at most the threshold. The structure agent proved the same range from the source (`structure/tree-checkers-reading.md`, Lemma 1); Section 2.5 confirms its Sections 3 and 4 as the author. For $k\le20$ (the limit of the program) it holds for every $W\le$ 69,810,262,081. Rules (R) and (P) use no number of the stream that can grow.
3. **Generator** [read from code]: $W=r(r+1)/2$ after round $r$ and every weight is at most $W$; with `--rounds 128`, as in all 1,306 commands, $W\le8{,}256$; at most 16 blocks. Then $126\cdot2^kW\le$ 68,174,217,216, a factor $1.4\cdot10^{8}$ below $2^{63}$.
4. **Records** [log]: the byte count and the sha256 of each stream were taken at the one `tee` that feeds `treecheck2p`; the driver of `treechk6` hashed what it read itself; both are stored and equal for 1,306 of 1,306 roots. The stored records of `treechk6` say "invalid 0" for all 11,439,961 entries with $W$, and by its source an entry with $W$ or a weight above $2\cdot10^9$ or with more than 16 blocks is invalid.
5. **Scan** [measured]: all 1,306 streams were written again today with the generator of the fleet packet. 1,306 of 1,306 have the byte count and the sha256 of the fleet records. Largest $W$: 8,256. Largest weight: 8,256. Most blocks at an entry with $W$: 13. Largest $126\cdot2^kW$: 2,064,642,048, that is $2.2\cdot10^{-10}$ of $2^{63}-1$.
6. **What follows.** By Lemma W and item 5 (or item 4), every evaluation of rule (D) that `treecheck2p` made on the 1,306 streams of the fleet was exact. This rests on the lemma (proven here by the author and, independently, by the structure agent) and on the scan or on the records; Section 3.6 says exactly on what.
7. **Other points found while reading** (Sections 1.4, 2.3 and 2.6): the thresholds on the command line are not validated; direction and pattern numbers above $2^{32}$ are read modulo $2^{32}$; a block string with a character that is not a block name is used as an index before the program refuses it. None of these occurs in the 1,306 streams [measured] or in the fleet commands [log].
8. **Three forms of entries** (Section 6): `treecheck2p` treats two `W` lines and characters after the digits of $W$ as `treechk6` does, and an entry with a `W` line and a `BRANCH`, `RULER` or `RULEP` line as well; it differs at a `SYM` line, which it skips [read from code; tested on 29 changed streams]. The generator writes none of these forms [read from code: seven lines of `nclose.cpp`]. In the 1,306 streams: no second `W` line, no `W` line that is not `W`, a space and digits, no `SYM` line, no line of an unknown kind [measured]; an entry with `W` and another rule line is excluded indirectly, by a count and a record of `treechk6`, and a second pass with a strict scanner counts it directly (Section 6.3).
9. **The earlier checkers** (Section 7): `treecheck` and the three versions of `treecheck2` accept the same crafted streams with the same false bounds [tested, 1,502 cases each], because the certificate check is the same text [read from code]. Lemma W holds for each with its own line numbers. `treecheck` alone prints `ALL FILES VALID` when it could not open its file; the stored outputs of its runs show the count of files read.
10. **Per claim** (Section 8): every run of C10, C11, C12 that used one of my checkers, with program version, stored output, files read, roots matched, thresholds, and for each set of streams the largest $W$, weight and number of blocks. Largest $126\cdot2^kW$ over all streams any of my checkers read for a claim: 2,064,642,048, a factor $4.5\cdot10^{9}$ below $2^{63}$. The 147 streams of C11 were written and checked again with the scanners in the pipe: 147 of 147 have the byte count and the sha256 of the tables of the packages; the checker of each package printed `ALL FILES VALID` for each, and `treechk6`, Verifier 2's checker, read the same bytes in the same pipes and closed 147 of 147 with no invalid entry (Section 8.4). The 15 files of the 14 pair class nodes and $N_3$, behind (T19) of C11 (version 1 had wrongly called their run a run of no claim), were read again as well: 13 are stored, the other two were written again with the byte count and sha256 recorded at the time; `treecheck` printed the four lines of its stored output of the run of record (`files 15`, 15 roots matched, `ALL FILES VALID`), and `treechk6` closed 15 of 15 with no invalid entry; largest $W$ 8,256, most blocks at an entry with $W$ 11.

## 1. The defect, confirmed

Program: `wtests.py` with `wlib.py`; log `wtests.log` [tested]. For every case the expectation is computed in Python integers of unlimited size from the written rule (`reductions/d6-light.md`, Section 4a.2), not by a checker; the value of a complete partition is computed from the definition of $H_6$. "False acceptance" means: the fleet binary printed `RESULT: ALL FILES VALID` at a threshold at which the exact evaluation refuses.

### 1.1 Crafted entries with huge weights

Each stream is one entry: the root itself as a leaf of rule (D), with one weight $v$ for both signs and every pattern of the chosen free directions, and $W=v$.

| root | $W$ = every weight | accepted at | "largest leaf bound" printed | exact evaluation |
|---|---|---|---|---|
| the empty node (126 dots), all 63 directions | 219,604,096,115,589,899 ($1.52\cdot2^{57}$) | 3921/1; refused at 3920/1 | `-6000/658812288346769697 = 3920.000000` | (C2) fails. The only bound of this node is 5040 |
| "01" and 124 dots (direction 1 placed in two blocks), all 62 free directions | 167,359,573,249,381,011 ($1.16\cdot2^{57}$) | 4673/1; refused at 4672/1 | `3272809432432331248/502078719748143033 = 4672.592593` | (C2) fails |
| the empty node, directions 1 to 47 (the structure agent's stream, as described to me by the orchestrator) | $2^{58}$ | 4240/1; refused at 4239/1 | `4240/1 = 4240.000000` | (C2) fails |

The complete output for the first row (file `streams/false_empty_node.txt` of the zip):

```
ok streams/false_empty_node.txt: inner 0, leaves by rule (R) 0, leaves 1, deepest chain 0, largest leaf bound -6000/658812288346769697 = 3920.000000, entries 1, stated N or sumPstar different from the recomputed: 0
files 1; valid at TAU = 3921/1: 1; inner nodes 0, leaves by rule (R) 0, leaves with a certificate 1 in total; largest leaf bound -6000/658812288346769697 = 3920.000000; leaves whose stated N or sumPstar differs from the recomputed value: 0; certificates read 1
(inner nodes, leaves) per file (count): (0, 1): 1
rule (P): leaves with verdict B 0; exempt leaves n_E = 0 (top-complete 0, with free class labels 0)
statement of a valid tree: n_E = 0: 13440 H_6 <= TAU for every pair-free completion of the root
RESULT: ALL FILES VALID
```

(The fraction in this output is itself damaged: numerator and denominator in lowest terms do not fit into 64 bits and are printed cut. The decimal number is the value the program computed.)

**The statements are false.** The partition with block string `010102031313030114240113030313010205011303031324010114031313030120560113030313420101400313130362010121031313030141420113030313` (7 blocks; found by my search program on 12 Nov, `generic.out` of `designs/tests/structure-theorem-data.zip`) is pair-free and has $13440H_6=4725$ from the definition [tested: function `exact_H`]. It is a completion of the empty node, and of the node "01…" because its first two labels lie in two blocks. So "$13440H_6\le3921$" and "$\le4673$ for every pair-free completion of the root" are false. With `--roots` naming the crafted root the result is the same.

**Other sizes** [tested]: the empty node with the weight $W$ for both signs of the directions 1 to $m$, for every $m=1,\dots,63$, at the threshold 5039 (every one of these is refused by the exact rule):

| $W$ | $m$ for which the fleet binary accepts | lowest bound it then prints |
|---|---|---|
| $2^{40}$, $2^{56}$, $2^{57}$ | none | |
| $2^{58}$ | 33 to 47 (15 values) | 4240 ($m=47$) |
| $2^{59}$ | 14 values between 17 and 55 | $14000/3=4666.67$ ($m=23$) |
| $2^{60}$ | 9, 10, 11, 25, 26, 27, 41, 42, 43, 57, 58, 59 | 4880 ($m=11$) |
| $2^{61}$ | 5, 13, 21, 29, 37, 45, 53, 61 | $14960/3=4986.67$ ($m=5$) |
| $2^{62}$, $2^{63}-1$ | none | |

A model of the program in which every 64-bit variable is reduced modulo $2^{64}$ (function `emu_D`) predicts each of these 567 verdicts. The smallest $W$ at which I obtained a false acceptance is the 167,359,573,249,381,011 of the table above. I did not search for the smallest possible one.

**At the roots of the fleet build** [tested]: the same one-entry scheme is applicable at 46 of the 1,306 roots (elsewhere $W\cdot g$ would wrap first). At one of them, QQ_8_0, the fleet binary accepts the crafted entry at the fleet threshold $\theta_Q$ with `--roots`, printing the bound 4682.83. This root closes at $\theta_Q$ without any weights (bound 4720), so the statement is true there and only the certificate is wrong. At no root did this scheme turn a bound above the fleet threshold into one below it; its largest effect is 84.7 (root TT_A_0: from 5040 to 4955.29, far above its threshold). This is one simple scheme. I have not shown that no crafted stream is accepted with a false statement at a fleet root, and I do not claim it.

### 1.2 Without weights

A complete partition (the two-block partition of the reductions agent's test stream, exact value $\frac{11680}3$), no weights, $W=1$, $2^{31}$, $2^{33}$, $2^{54}$, $2^{57}$, $2^{58}$, $2^{60}$, $2^{62}$, $2^{63}-1$, $2^{63}$, $2^{64}+5$, $10^{30}$, at the thresholds 3100, $\frac{11680}3$ and $\frac{11679}3$ [tested]: never a false acceptance. Up to $W=2^{58}$ the three verdicts are right and the bound printed is $\frac{11680}3$. From $W=2^{60}$ on the entry is refused at all three thresholds with "(C2) fails", which is a false refusal at $\frac{11680}3$. This agrees with the orchestrator's test.

### 1.3 Real certificates multiplied by a factor

Seven leaves of the streams of QQ_1_0 and TT_B_0 (4 to 8 blocks, 21 to 26 free directions), each with $W$ and all weights multiplied by a factor $s$: 60 to 65 factors per leaf, the powers of 2 up to $W<2^{63}$ and factors just below and above the range of Lemma W. By the exact rule the bound $B$ of the leaf does not change. Each is run at $B$ (must be accepted) and at $B-10^{-6}$ (must be refused) [tested]:

- inside the range $126\cdot2^kW\le2^{63}-1$: 618 of 618 verdicts right;
- outside: 183 right, 71 false refusals, no false acceptance. The first false refusal of each leaf is at 12.9 to 36.9 times the limit of the lemma.

So plain multiplication of a valid certificate never produced a false acceptance; the false acceptances of Section 1.1 need weights chosen for the purpose.

### 1.4 Numbers that do not fit, thresholds, block names

[tested, on a real leaf at its exact bound, unless said otherwise]

- **Read modulo $2^{32}$.** A pattern number $z$ written as $z+2^{32}$ and a direction $a$ written as $a+2^{32}$ in a `w` line are accepted: the program reads $z$ and $a$ (line 146: `int a = strtol(...)`, `(int)z`). The same for a direction of a `RULER` line (line 138). The certificate the program has read is valid, so no false bound arises; but the stream as written is not a certificate.
- A weight written as $2^{63}$ plus its value is refused ((C1)); $W$ written as $2^{64}+W$ is refused; `W -5`, `W 0`, `W abc` are refused ("no certificate at a leaf").
- **The threshold is not validated.** `treecheck2p NUM DEN` with DEN = 0 or a negative DEN accepts a complete partition of value $\frac{11680}3$ (tested with `1 0`, `-1 -1`, `3100 -1`). With a denominator of $2^{58}$ or $2^{60}$ and a leaf with $W$ near the limit of the lemma, the 128-bit comparison overflows and a threshold of 32 or 8 is accepted; with $2^{54}$, $2^{55}$, $2^{56}$ the verdicts are right. This is an argument of the call, not part of a stream. The thresholds of the fleet build are five fractions with denominators of at most 166,656, recorded in every `ROOT` line [log].
- **Block names.** A block string in which a block is named `A`, `!` or `~` is refused in the three cases tested ("block string not canonical"). But the refusal comes after the last line of the stream, and before it `checkCert` uses the characters of the string as indices (line 37, through `digit` in line 24). For a character that comes before `W` in the ASCII order and is neither a digit nor the dot the index is negative, and the program writes outside its array. That is undefined behaviour [read from code]. I have not constructed a wrong verdict from it and cannot exclude one.

### 1.5 Rules (R) and (P)

[tested] One entry of rule (R) (entry 1 of the tree of the D child DT 0/0 at 4725; value of the rule 4725 by my own evaluation in Python) and one of rule (P) (entry 8 of the tree of $N_B$; bound $\frac{14095}3$): accepted at the value, refused just below it, also when the threshold is written with $2^{40}$ in numerator and denominator (and with $3\cdot2^{48}$ in the denominator for (P)). $p$, $n$, the identifier, $n_L$ written with $2^{32}$ added: refused ("format"). The only deviation is the direction of a `RULER` line written as $a+2^{32}$ (Section 1.4).

## 2. The range in which `treecheck2p` is exact

Source: `src/treecheck2p.cpp` of `designs/tests/ladder-runner-packet.zip`, sha256 `10ae98b7628c5110973eeb10ea1438b91d6a4f9a22067d70cc6adf1015a5c2d6`, 166 lines. Everything in this section is [read from code] by its author; the tests of Section 1 are the only check of it so far.

### 2.1 The variables of rule (D)

Function `checkCert`, lines 30 to 50. $k$ = number of blocks, $K=2^k$, $f$ = number of free directions.

| quantity | variable, line | width | read or computed |
|---|---|---|---|
| $W$ | `e.W`, 137 | 64 bits | `atoll` |
| weights $w_a^\pm(z)$ | `wt`, 34; read in 146 | 64 bits | `strtoll` |
| direction $a$, pattern $z$ of a weight | 146 | 32 bits | `strtol`, then cut to `int` |
| $P_z(x)$, $P^*_z$, $P^*_z-P_z(x)$ | `P`, `mx`, `d`, 39 to 40 | 32 bits | from the block string |
| $\sum_zP^*_z$ | `sumP`, 38 to 39 | 64 bits | |
| $g_z(x)$ | `g`, 40 | 64 bits | |
| left side of (C2), $\sum_aw_a^{\sigma_a(x)}(z)$ | `sum`, 40 | **64 bits** | sum of $f$ weights |
| right side of (C2), $W\,g_z(x)$ | `e.W * g`, 40 | **64 bits** | product |
| $L_a(*,*)$; $L_a(i,*)$, $L_a(*,i)$; $L_a(i,j)$ | `best`, 42; `2 * a1`, `2 * a2`, 43; `4 * a`, 44 | **64 bits** | sums of weights |
| $\sum_a\min_oL_a(o)$ | `sumMin`, 41 and 45 | **64 bits** | |
| $N$ | `N`, 46 | 128 bits | |
| numerator and denominator of the bound | `R.bound.n`, `R.bound.d`, 48 | 128 bits | |
| threshold | `TN`, `TD`, 27 and 118 | 128 bits, read by `atoll` | |
| comparison with the threshold | 49 | 128-bit products | |
| stated $N$, stated `sumPstar` | `e.N`, `e.sumP`, 144 to 145 | 64 bits | `atoll` |

The program refuses an entry with more than 20 blocks, with $W<1$, or with a half-placed direction before any of this (lines 31 and 32). No line tests the size of $W$.

### 2.2 Lemma W

**Lemma W.** Let an entry of a stream have a block string $s$ of 126 characters `.`, `0` to `9`, `a` to `z`, with $k\le20$ block names and no half-placed direction. Let $W\ge1$ be the number the program has read from the `W` line and $w$ the table of weights it has read ($w_a^\pm(z)$ for the free directions $a$ of $s$ and $0\le z<2^k$; zero where the entry gives none). Let the threshold be $\tau=\frac{\text{NUM}}{\text{DEN}}$ with $1\le\text{NUM}<2^{63}$ and $1\le\text{DEN}<2^{55}$. If
$$126\cdot2^k\cdot W\ \le\ 2^{63}-1,\tag{H}$$
then every integer that `checkCert` computes is the integer of `reductions/d6-light.md`, Section 4a.2, and `checkCert` reports "closed" if and only if (C1) and (C2) hold for $(W,w)$ and $3360+\frac{80N}{3\cdot2^kW}\le\tau$. The bound it reports is this fraction. In particular an entry accepted by rule (D) under (H) is a certificate of the node $s$ in the sense of Section 4a.2, and Theorem 5 there bounds $13440H_6$ of every completion of $s$ by $\tau$.

*Proof.* Write $K=2^k$, $M=2^{63}-1$, and let $f\le63$ be the number of free directions. (H) gives $63W\le M$ and $2fKW\le M$.

1. *Lines 36 to 40, the node.* For a fixed pattern $z$ and a point $x$, a placed direction $a$ contributes to $P_z(x)$ the terms $-\chi_a(x)$ of $(a,0)$ and $+\chi_a(x)$ of $(a,1)$, each only if its block is kept: a number in $\{-1,0,1\}$. So $|P_z(x)|\le63-f$. The sum of $P_z$ over the 64 points is 0, so $P^*_z\ge0$. Hence $0\le P^*_z-P_z(x)\le2(63-f)$, $0\le g_z(x)\le63-f$ and $0\le\sum_zP^*_z\le63K$. All of these fit into 32 bits.
2. *Line 35, (C1).* Each weight read is compared with 0 and with $W$. After this line $0\le w\le W$ for every weight of the table.
3. *Line 40, (C2).* The variable `sum` is a sum of $f$ weights; all its partial sums lie between 0 and $fW\le63W\le M$. The product $W\,g_z(x)$ is at most $63W\le M$. Both sides are exact, so the comparison is (C2) at $(z,x)$. The loop runs over all $K$ patterns and all 64 points.
4. *Lines 42 to 45, the minimum.* Line 42 computes $L_a(*,*)$, a sum of $2K$ weights. Line 43 computes for every block $i$ the two sums `a1`, `a2` of $K$ weights each and from them $L_a(i,*)=2\,\texttt{a1}$ and $L_a(*,i)=2\,\texttt{a2}$. Line 44 computes for every ordered pair $i\ne j$ a sum `a` of at most $K/2$ weights (one for each pattern with $z_i\ne z_j$) and $L_a(i,j)=4\,\texttt{a}$. Every one of these numbers and every partial sum is at most $2KW\le M$. These are all $k(k-1)+2k+1$ placements, so `best` is $\min_oL_a(o)$. The variable `sumMin` is a sum of $f$ such minima, at most $2fKW\le M$.
5. *Line 46, $N$.* In 128 bits: $|2W\sum_zP^*_z|\le126KW$, $fKW\le63KW$, `sumMin` $\le126KW$; no overflow. So $N$ is the integer of Section 4a.2, and $-63KW\le N\le189KW$.
6. *Lines 48 and 49.* The numerator $10080KW+80N$ is at most $25200\,KW$ in absolute value, the denominator is $3KW>0$. With $KW\le M/126$: $25200\,KW\cdot\text{DEN}<200\cdot2^{63}\cdot2^{55}<2^{126}$ and $\text{NUM}\cdot3KW<2^{63}\cdot2^{58}=2^{121}$. Both products fit into 128 bits, so line 49 compares the bound with $\tau$ exactly.
7. *Line 47.* The stated $N$ and `sumPstar`, if present, are compared with the exact values. A difference can only lead to `NOT ALL VALID`.

So the function returns "closed" exactly when (C1), (C2) and the comparison hold. $\square$

### 2.3 Remarks

- **Sharper hypothesis.** The proof uses only $63W\le2^{63}-1$ and $2f\,2^kW\le2^{63}-1$.
- **Size of the range.** For $k\le20$: every $W\le$ 69,810,262,081. For $k\le16$: every $W\le$ 1,116,964,193,296. For $k=0$: $W\le$ 73,201,365,371,863,300.
- **The numbers as read.** `atoll` and `strtoll` of the C library used return $2^{63}-1$ for a larger number. Under (H) $W<2^{63}-1$, so a `W` line with a plain decimal number was read as written; a weight written as $2^{63}$ or more is read as $2^{63}-1>W$ and fails (C1) [tested]. Directions and pattern numbers are read modulo $2^{32}$ (Section 1.4): the lemma speaks of the table as read.
- **The threshold.** The hypothesis $1\le\text{DEN}<2^{55}$ is needed (Section 1.4).
- **The rest of the walk.** Identifiers are read with `atoi` and `sscanf("%d")`. Two identifiers that coincide after that can only attach a `BRANCH` line to another entry; an entry with a `BRANCH` line is closed only if the direction is free and all its children, which the checker generates, are closed. I see no false acceptance from this [read from code; not tested].
- **Outside the range** [read from code; tested in Section 1]: the two sides of (C2) and the sums of line 42 to 45 are reduced modulo $2^{64}$ in this binary (by the C++ standard the behaviour is undefined). (C2) can then pass for weights that violate it, or fail for weights that satisfy it; `sumMin` can come out too large or too small. $N$ and the comparison are then exact for the wrong `sumMin`. A false acceptance needs `sumMin` too large; since `sumMin` is below $2^{63}$, the bound printed is never more than $\frac{80}{3}\cdot\frac{2^{63}}{2^kW}$ below the bound without weights.
- **The earlier versions.** `treecheck.cpp` and the three versions of `treecheck2.cpp` have the same statements for (C2) and for the minimum: Section 7.

### 2.4 Rules (R) and (P)

[read from code: functions `checkR`, lines 54 to 68, and `checkP`, lines 78 to 101] Neither rule has a scale or weights. The numbers taken from the record are the plane $p,u,v$ (range tested in lines 56 and 81), the directions of a `RULER` line (at most 48, range tested in line 58 after the reduction to 32 bits) and the counts $n_L$, $n_F$ of a `RULEP` line (at most 9 digits, compared with counts of at most 96). Everything else is computed from the block string: sums of at most 96 terms $\pm1$. For (R) the number compared with the threshold is $10080+5\,(4\sum_zM_z+16\,(48-n)+51)$ with $|\sum_zM_z|\le576$, between $-1185$ and $25615$. For (P) it is $14175-20K$ with $0\le K\le576$. Both comparisons are made in 128 bits (lines 67, 99 and 100) and are exact for every $1\le\text{NUM},\text{DEN}<2^{63}$. Tests: Section 1.5.

### 2.5 The structure agent's reading, confirmed

`structure/tree-checkers-reading.md` (sha256 `bef396b6cda8097670b0114cf506c715f51bca8f938b27af132d1ce0a2337212`) has in its Section 4 a range lemma for `treecheck2p` with its own proof (its Lemma 1), and in its Section 3 what the program does with the three forms of Section 6 below. As the author of `treecheck2p` [read from code]:

- **Its Section 4.1, Lemma 1: correct.** The hypothesis is (H). Its table of the 64-bit values of lines 39 to 45 with their bounds is right line by line. Its bounds are a little sharper than mine: it uses $|P_z(x)|\le63-f$ also for `sumP`, which gives $|N|\le126\cdot2^kW$ where step 5 above has $-63\cdot2^kW\le N\le189\cdot2^kW$; so it can allow DEN $<2^{56}$ where Lemma W says DEN $<2^{55}$. Both statements are true. Its condition on the characters of the block string is needed and is in Lemma W as well.
- **Its Sections 4.2 (rules (R), (P), threshold) and 4.3 (outside the range, stream B): correct.** Stream B is the stream `false_structure_agent.txt` of Section 1.1, with the outcome it reports (accepted at 4240, refused at 4239). That (H) is sufficient and not necessary agrees with Section 1.3.
- **Its Section 3.1 (the three forms): correct**, including the difference at a `SYM` line and its list of lines that the two programs read differently. My cases of Section 6.1 add one instance to that list: an identifier that is not a plain number makes `treecheck2p` skip the `BRANCH` line (covered by its condition "decimal identifiers").
- **Its Section 3.2 (the seven writing lines of `nclose.cpp`): correct**; Section 6.2 has the same list from my side.
- Its Section 7, "`treecheck2p` reads its input to the end": correct; line 132 is the only reading loop and nothing leaves it early.

### 2.6 Limits of `treecheck2p`, in one list

What the program does not test, and what it does outside the range. The four remarks of the structure agent's Section 8 are items 2 to 5; I confirm each.

1. **Rule (D) is exact only under (H).** Outside it false acceptances exist (Section 1) [tested].
2. **The threshold is not validated** (line 118, `atoll`): a denominator 0 or a negative one accepts, and a huge denominator can overflow the 128-bit comparison (Section 1.4) [tested]. The threshold used is printed in the line `valid at TAU = NUM/DEN`; the fleet driver wrote "checker VALID" only if that line had the numbers of its table (`run_part.py`, line 58).
3. **The characters of a block string are used as an index before the canonical test** (function `digit`, lines 24, 31, 37; the canonical test is line 149): undefined behaviour for an entry with a `W` line whose block string has other characters than `.`, `0` to `9`, `a` to `z`. In my three cases the file was refused; the structure agent saw a segmentation fault with capital letters. No acceptance was seen [tested].
4. **Lines it does not know are skipped**, among them a keyword that is not in the first column or is followed by a tab, and every `SYM` line (Section 6.1) [tested].
5. **The printed "largest leaf bound"** is cast to 64 bits (`fracStr`, line 26), and the comparison that selects it is a 128-bit product of two bounds (line 25); for a huge $W$ the printed value can be wrong although the verdict, which is computed separately (line 49), is right. The line "-6000/658812288346769697" of Section 1.1 is an instance. The printed fraction is right if $25200\cdot2^kW<2^{63}$, that is $2^kW<3.6\cdot10^{14}$; in the 1,306 streams $2^kW\le6.8\cdot10^7$ (Section 3.4) [read from code].
6. **Numbers read modulo $2^{32}$**: directions and pattern numbers of weight lines (line 146), directions of a `RULER` line (line 138), identifiers (lines 133, 134) [tested, Section 1.4].
7. **`BRANCH` lines are matched by number, anywhere in the file** (line 134); two lines with different directions for one number refuse the file. A block string that occurs in several entries: the first entry is used, or one with a `BRANCH` line if there is one (lines 149 to 151) [read from code].
8. At most 20 blocks at a leaf of (D) (line 32) [read from code].

## 3. $W$ in the streams of the 1,306 trees

### 3.1 The bytes that `treecheck2p` read, and where their hash is recorded

[read from code: `run_root.sh` (sha256 `e0f20fd6530d397b82209cec3e783f8a68bedc27231291dc6817181f7af9eb9a`) and `run_part.py` (`72090fc004843fe63daf4a7b588a47b7996ea874a9cb40a9605c5df70d356e46`) of the fleet packet; both are in its `SHA256SUMS`, which `setup.sh` checks]

- **One generation, one `tee`.** `run_root.sh`, line 19: `nclose ... --rounds 128 ... --cert - | pipebuf.py | tee -p f1 f2 f3 | treecheck2p NUM DEN --threads 1 --roots ROOTLINE -`. The standard output of this `tee` is the standard input of `treecheck2p`. Line 16: `sha256sum < f1`. Line 17: `wc -c < f2`. Line 18: `pipebuf.py < f3 | ladder_check.py`, the driver of `treechk6`. There is no second run of the generator.
- **What the `ROOT` line holds.** "bytes" is the output of `wc -c` on the branch `f2`, "sha256" the output of `sha256sum` on the branch `f1` (`run_part.py`, lines 56 and 68 to 70). `treecheck2p` does not count or hash its input. That it received the same bytes rests on the one `tee`: line 20 of `run_root.sh` stores the exit codes of the generator, the buffer, `tee`, `treecheck2p`, `sha256sum` and `wc`, and `run_part.py`, line 57, writes "checker VALID" only if all six are 0. `treecheck2p` gives a verdict only after the end of its input.
- **What the checker-2 side holds.** The driver `ladder_check.py` (Verifier 2's) hashes and counts what it reads from its branch and passes on to `treechk6` (its lines 90 to 102) and writes `stream_bytes` and `stream_sha256` into the record `NAME.chk` and `bytes=`, `sha256=` into its output line, which the runner copies as the `CHECKER2` line. So the checker-2 side records byte count and sha256, not only a byte count. `run_part.py`, line 64, writes "second checker ACCEPTED" only if that line has the byte count and sha256 of the `ROOT` line.
- **Where they are stored.** `designs/tests/ladder-results/ladder_part_P.txt` (the `ROOT` and `CHECKER2` lines) and `ladder_part_P_checker2.zip` (the records `NAME.chk`), $P=1,\dots,24$. The sha256 of the 48 files are in `designs/ladder-certified-build.md`, Section 2; I recomputed all 48 today and they are equal (`designs/paper-trees.md`, Section 8).
- **Who compared them with `ladder.tsv`** (the table of the sizing run in the packet, sha256 `757315ac9f852e1b39e55205dfb10de7bf4ed6a20dc5629f6651b47a0a9d7ddd`): the runner at run time, root by root ("sizing run EQUAL" in 1,306 of 1,306 `ROOT` lines [log]); my collection of 12 Nov (`designs/tests/ladder-collection.zip`); Verifier 2 on 12 Nov, its records against my sizing tables as multisets, family by family (`verification2/ladder-trees-check.md`, Section 4) [carried]; today the reductions agent and the orchestrator [carried: the orchestrator's message]; and today my `records.py` [log: `records.log`, `records.tsv`]: for 1,306 of 1,306 roots the byte count and sha256 of the `ROOT` line, of the `CHECKER2` line and of the record `NAME.chk` are those of `ladder.tsv`, with the same root string and threshold; byte sum 212,122,343,009.

So a stream written again with the byte count and sha256 of `ladder.tsv` has the bytes that both pipelines hashed on the fleet.

### 3.2 The generator: a bound by construction

[read from code: `src/fpbound.hpp` (sha256 `49d126a84a0cc90eb1a1c0a5ad54cdeb17e98e440deb205a91b6abed542101b5`) and `src/nclose.cpp` (`4740ab3e7045e69a4f33f9de90345520adc973b4160bb0033a74167f5ee80bf6`) of the fleet packet. This is the author's reading; it is a support separate from the measurement of Section 3.4.]

- `fpbound.hpp`, line 43: `ll W = 0;`. Line 51: `W += r;` once in each round $r=1,2,\dots$ of the loop of line 44. So after round $r$: $W=r(r+1)/2$ (the comment in line 6 says the same).
- Line 50: `wz[j] += r;`, at most once for each pair (pattern, direction) in round $r$. So every weight is at most $1+2+\dots+r=W$. The weights are 32-bit (`std::vector<int32_t> w`, line 11).
- The loop ends at `Rmax` at the latest (line 64, `r == Rmax`). `Rmax` is the argument `ROUNDS` of `nclose.cpp` (calls in lines 68, 82, 103, 122, 124), set by `--rounds` (line 112).
- `nclose.cpp`, line 92 (`writeLeaf`): the `W` line is `r.W`, the $W$ of the last round, and the weights are the table `ws.w` of that round. Line 102: a complete partition is written as `W 1` without weights.
- `fpbound.hpp`, line 22: more than 16 blocks, and line 24: more than 32 free directions, give `tooBig`; such a node is not closed at the node and no `W` line is written for it.
- **The commands.** `--rounds 128` is literal in line 19 of `run_root.sh`, the only place where the runner calls the generator for a tree. The command of each root is written by line 18 of the same script into the record `NAME.chk` (line "producer": list, line, threshold, `--rounds 128`, options): `--rounds 128` in 1,306 of 1,306 records, each with the list, line, threshold and options of `ladder.tsv` [log: `records.log`]. (The producer line is a text composed from the variables of the command in the next line of the script, not a copy of the command.)

Hence, by this reading: in every stream of the build $W\le128\cdot129/2=8{,}256$, every weight is at most $W$, and an entry with weights has at most 16 blocks; $126\cdot2^{16}\cdot8256=$ 68,174,217,216.

### 3.3 The records of `treechk6`

One line, since the count was made twice before mine (reductions agent, orchestrator): my `records.py` finds the same [log: `records.log`]: "invalid 0" in all 1,306 records, 11,439,961 entries with $W$ in all, "valid but above tau" 0, largest number of blocks at a leaf 13.

What "invalid" counts, by the source `treechk6.cpp` of `verification2/ladder-check-packet.zip` (Verifier 2's program; my reading of its lines, to be confirmed by its author) [read from code]: an entry with a `W` line and without `BRANCH`, `SYM`, `RULER`, `RULEP` is counted in "with W" (line 229) and is "invalid" if `checkCert` does not return valid (line 209). Line 75 returns not valid if the entry has more than 16 blocks, $W<1$, $W>2{,}000{,}000{,}000$, or a line that could not be read. Line 171 marks the entry unreadable if a weight is above 2,000,000,000, a pattern number above 70,000 or a direction above 1,000. The last `W` line of an entry counts in both checkers (its line 188, my line 137). What this count does not cover, namely entries that `treechk6` did not read as certificates and lines that the two programs read differently, is the subject of Section 6.

So by these records every entry with $W$ of the 1,306 streams has $W\le2\cdot10^9$, weights of at most $2\cdot10^9$ and at most 16 blocks, as `treechk6` read them; then $126\cdot2^kW\le1.66\cdot10^{16}$, a factor 558 below $2^{63}$.

### 3.4 The scan of all 1,306 streams written again

[measured] Programs: `wscan.cpp` (new today; it checks no rule and decides nothing) and `wscan_all.py`. For each root of `ladder.tsv` the generator of the fleet packet (binary sha256 `0db3b2de68bcf3adf5e765ad7205d722c4c7ad290ca9d8481de9d6699562137f`, the value in the header of the 24 fleet files) is run with the command of the build; its output is hashed and counted and passed to `wscan`. No checker is in the pipe and nothing is stored but one line per root. Four streams at a time, from 21:43 to 22:48 UTC on 18 Nov on my machine: 3,948 s of wall time.

| family | roots | byte count equal to the fleet records | sha256 equal to the fleet records | bytes | entries with $W$ | largest $W$ | largest weight | most blocks at an entry with $W$ | most free directions | largest $126\cdot2^kW$ |
|---|---|---|---|---|---|---|---|---|---|---|
| TT: $N_A$, $N_B$ | 2 | 2 | 2 | 215,577,148 | 59,594 | 8,001 | 8,001 | 8 | 26 | 76,656,384 |
| UV | 5 | 5 | 5 | 3,341,265,936 | 546,743 | 8,256 | 8,256 | 10 | 25 | 262,176,768 |
| $\bar Q\bar Q$ | 14 | 14 | 14 | 1,676,690,616 | 204,832 | 8,256 | 8,256 | 11 | 27 | 238,081,536 |
| D children | 1,013 | 1,013 | 1,013 | 20,296,883,840 | 2,755,050 | 8,256 | 8,256 | 11 | 26 | 266,305,536 |
| E | 104 | 104 | 104 | 73,296,756,314 | 4,689,772 | 8,256 | 8,256 | 13 | 21 | 921,231,360 |
| F | 168 | 168 | 168 | 113,295,169,155 | 3,183,970 | 8,256 | 8,256 | 13 | 20 | 2,064,642,048 |
| **all** | 1,306 | 1,306 | 1,306 | 212,122,343,009 | 11,439,961 | 8,256 | 8,256 | 13 | 27 | 2,064,642,048 |

"Equal to the fleet records": equal to `ladder.tsv` and, by `records.tsv`, to the `ROOT` line, the `CHECKER2` line and the record `NAME.chk` of the root. The table per root (`scan_table.tsv` in the zip) has for each of the 1,306 roots: byte count equal yes or no, sha256 equal yes or no, entries with $W$, largest $W$, largest weight, most blocks, most free directions, largest $126\cdot2^kW$.

Further figures of the scan [measured: `scan_summary.log`]: generator and scanner ended with exit code 0 for 1,306 of 1,306 roots. The streams have 426,822,588 lines and 11,658,304 entries, the numbers in the records of `treechk6`; 217,660 `BRANCH` lines (the inner nodes), 683 `RULEP` lines (681 leaves with verdict B and 2 exempt leaves), 11,439,961 `W` lines, for each root the number of entries with $W$ in its record of `treechk6`; 32,957,966,743 weights. Largest pattern number 8,190, largest direction number 63, largest stated $N$ 838,386,848, most blocks of any block string 13, largest $2f\,2^kW$ 589,897,728. In no stream: a block string that is not 126 characters, has a character that is not a block name, is not canonical or has a half-placed direction; a `W` line that is not a plain number, is 0, comes twice in an entry or before the block string; a weight above the $W$ of its entry; a pattern number of $2^k$ or more; a direction outside 1 to 63; a number above 63 bits; a `SYM` or `RULER` line; a line of another kind, an empty line, a tab or a carriage return. Sum of the times of the 1,306 pipes: 15,784 s.

So in all 1,306 streams the largest value of $126\cdot2^kW$ is 2,064,642,048, which is $2.2\cdot10^{-10}$ of $2^{63}-1$.

### 3.5 The streams of mine that are stored

[measured: `stored.py`, `stored.log`] Every member of a zip under `designs/` that begins with `NODE `: 250 streams in 14 zips, 593,082,066 bytes, 924,326 `W` lines; largest $W$ 8,256, largest weight 8,256, most blocks at an entry with $W$ 11, largest $126\cdot2^kW$ 230,307,840. (The reductions agent's scan of all zips of the folder, `paper/checks/checker-W-defect.zip`, also found 8,256 as the largest $W$ [carried].)

### 3.6 What follows for the fleet build, and on what it rests

**Statement.** In each of the 1,306 streams that `treecheck2p` read on the fleet, every entry with $W$ satisfies hypothesis (H) of Lemma W, with a margin of a factor $4.5\cdot10^{9}$. The five thresholds satisfy the hypothesis on the threshold. So for every leaf of rule (D) of these trees, the program accepted if and only if the entry is a certificate with bound at most the threshold. The defect of Section 1 did not act on these streams.

It rests on:

1. Lemma W: proven above from the source by its author [read from code]; tested inside the range on 618 cases [tested]; the structure agent proved the same range independently from the source [carried: `structure/tree-checkers-reading.md`, Lemma 1; Section 2.5].
2. One of two independent supports for the size of $W$ in the streams:
   - the scan of Section 3.4 [measured]: by a program of mine, on streams written again today that have the byte count and sha256 recorded on the fleet for both pipelines (Section 3.1);
   - or the records of `treechk6` (Section 3.3) [log], with the reading of four lines of its source, for streams whose lines have the forms of the generator (Section 6).
   The reading of the generator (Section 3.2) agrees with both and is a third support, of another kind (code, by its author).
3. For the block strings (Section 1.4, last item): the scan found no block string with a character that is not a block name, none that is not canonical, none with a half-placed direction, in any of the 1,306 streams [measured].

What it does not cover: rules (F), (R), (P) and the walk of the tree are not touched by the defect, and nothing here is a new check of them; that the source implements the rules is the question of caveat (ix) of row 46, which a reading by another agent answers, not this page; the checkers of other agents. My earlier checkers and the streams of C10 and C11 are in Sections 7 and 8.

## 4. Cost of repeating

| what | where | cost | basis |
|---|---|---|---|
| write all 1,306 streams again and scan them (no checker) | my machine, 4 CPUs | 66 minutes of wall time, done today | [measured] |
| the same | 24 fleet machines, two pipes each | under 10 minutes of wall time and about 2 machine-hours with the set-up | [estimate] from the generator's 16,222 CPU s for all 1,306 roots (`designs/level7-next-floor-sizing.md`) and today's scan |
| the same with a reading by a guarded checker in the pipe | my machine | about 2.5 to 3 hours | [estimate]: generator 16,222 CPU s; checker 75.8 CPU s per GB as measured for `treecheck2p` in my trial of 12 Nov (`designs/ladder-runner-packet.md`, Section 4), that is 16,100 CPU s for 212.1 GB; on 4 CPUs |
| the same | 24 fleet machines, as the build of 12 Nov but with the guarded checker in the place of `treecheck2p` and without or with `treechk6` | about 3.3 or 4.8 machine-hours; 15 to 20 minutes of wall time | [estimate] from the 4.81 machine-hours of the build [log] and the CPU shares of my trial |
| the same on agents' own machines | $n$ machines like mine | about 3 hours divided by $n$ | [estimate] |

No fleet job was started. The first part of the structure agent's reading of the checkers, `structure/tree-checkers-reading.md`, has been in the shared folder since 22:17 UTC on 18 Nov; Section 2.5 refers to it. A reading of the guarded copy by another agent has not been asked for.

## 5. The guarded copy `treecheck2q`

`treecheck2q.cpp` (in the zip; sha256 `c20c7fab36e11095bb306de48c04c400398965aee6acb91ac8e8b89b75babfc1`) is the text of `treecheck2p.cpp` with five guards, each marked `GUARD` in the source; `q.diff` lists the 8 lines of `treecheck2p.cpp` that are replaced and the 25 lines that replace them or are added:

- G1: an entry with weights is refused unless $126\cdot2^kW\le2^{63}-1$;
- G2: a block string with a character other than `.`, `0` to `9`, `a` to `z` is refused before its characters are used;
- G3: direction and pattern numbers that do not fit are refused, not reduced;
- G4: the threshold must satisfy $1\le$ NUM and $1\le$ DEN $<2^{55}$;
- G5: the comparison of two leaf bounds for the line "largest leaf bound" and its printing cannot overflow.

It is **not** the program that read the 1,306 trees, it has been read by nobody else, and no result rests on it. Tests [tested]: on the 1,519 cases of Section 1 it has no false acceptance and no reading modulo $2^{32}$ (`wtests.log`, column "guarded"); inside the range of the lemma it gives the verdict of the fleet binary in every case; on the complete streams of QQ_1_0 and TT_B_0 its output is identical to that of `treecheck2p`; the 33 controls of `designs/tests/treecheck2p-controls.zip` and the scripts for rules (P) and (R) give the same verdicts and reasons as with `treecheck2p` (`controls_q.log`).

## 6. Three forms of entries that the records of `treechk6` do not exclude

The question (orchestrator, after `verification2/checker-W-range.md`): "invalid 0" bounds $W$ and the weights only in the entries that `treechk6` read as certificates. By its author `treechk6` does not look at $W$ and the weights of an entry that also has a `BRANCH`, `SYM`, `RULER` or `RULEP` line, it takes the last of several `W` lines, and it ignores what follows the digits of $W$. What does `treecheck2p` do with these forms, can the generator write them, and how many are in the 1,306 streams?

The structure agent's report `structure/tree-checkers-reading.md` (sha256 `bef396b6cda8097670b0114cf506c715f51bca8f938b27af132d1ce0a2337212`), Section 3, answers the first two parts. My tests below were written before I read it and agree with its table; Section 2.5 confirms its text as the author of the program.

### 6.1 What `treecheck2p` does

[read from code] A line counts only if it begins, in its first column, with one of the keywords `NODE`, `BRANCH`, `blk`, `W`, `RULER`, `RULEP`, `sumPstar`, `N`, `w` and one space (lines 133 to 146). Every other line is skipped without a message: there is no final `else`. A `BRANCH` line is not a part of an entry: line 134 stores its direction under the number that `sscanf("%d %d")` reads, wherever the line stands; if `sscanf` does not find two numbers the line is skipped. Every `W` line overwrites the value (line 137), so the last one counts, and `atoll` stops at the first character that is not a digit. `checkCert` is computed for every entry with a `W` line (line 129), but its result is used only at a node without `RULEP`, without `RULER` and without a `BRANCH` line for its number (lines 105 to 108).

[tested: `wforms.py`, `wforms.log`; the streams are in `forms/`] Base: the stream of root DD_120_0 of the fleet build (77,090 bytes; 5 inner nodes, 56 leaves of (D), 5 of (P); threshold $\frac{264553}{56}$), written by the generator and equal to `ladder.tsv` in byte count and sha256. Each case changes one entry and is given to `treecheck2p` (fleet binary), to `treechk6` (fleet binary of `verification2/ladder-check-packet.zip`, called as its driver calls it) and to my scanners. 29 changed streams:

| form | cases | `treecheck2p` | `treechk6` | same verdict |
|---|---|---|---|---|
| 1. `W` and weights in an entry with `BRANCH` | f1a (`W 1` added to the root entry), f1b (a false certificate with huge $W$ added to the root entry), f1c (`BRANCH` added to a leaf entry) | not used for the verdict: f1a, f1b accepted with the bound of the base stream ("certificates read 57": the certificate is computed and discarded); f1c refused, "a child of node 1 is not in the file" | the same: f1a, f1b accepted, "with W 56"; f1c refused | yes |
| 1. the same with `RULEP` | f1d, f1e (added to a (P) entry), f1f (an invalid `RULEP` line added to a leaf entry) | rule (P) decides, no fall-back to the weights: f1d, f1e accepted, f1f refused | the same | yes |
| 1. the same with `RULER` | none (the base has no (R) leaf) | [read from code, line 107] rule (R) decides | (R) only, by its author | |
| 1. the same with `SYM` | f1g (a `SYM` line added to a leaf entry), f1h (the same and the certificate made invalid) | **the `SYM` line is skipped and the entry is used as a leaf with its $W$**: f1g accepted, f1h refused with "(C1) fails" | the entry is counted "with SYM", its $W$ is not looked at; here the root is not closed in both | **no** for f1g |
| 2. two `W` lines | f2a (`W 999999999`, `W 21`), f2b (`W 21`, `W 0`), f2c ($2^{58}$, then 21), f2d (21, then $2^{58}$) | the last counts: accepted, refused, accepted, refused | the same | yes |
| 3. characters after the digits | f3a to f3g: `W 21abc`, `W 21 7`, `W +21`, `W  21`, `W 021`, `W 21.9`, `W 0x10` | read as 21 (the last one as 0, refused) | the same | yes |

So `treecheck2p` treats forms 2 and 3 as `treechk6` does, and form 1 as `treechk6` does for `BRANCH`, `RULER` and `RULEP`. It differs for `SYM`, which it does not know.

Outside the three forms the two programs read some lines differently [tested]. In some of these cases `treecheck2p` uses as a certificate a $W$ that `treechk6` did not look at (f1k, f1l), or another $W$ than `treechk6` (f2e, f2f, f2g):

| lines | cases | `treecheck2p` | `treechk6` |
|---|---|---|---|
| an identifier that is not a plain number, here `NODE 0x` and `BRANCH 0x 51` | f1j, f1k (with `W 1` added) | `sscanf` fails, the `BRANCH` line is skipped, the entry is a leaf: refused, in f1k with "bound above TAU": it read the $W$ | identifiers are compared as strings: a `BRANCH` entry; accepted |
| a blank or a tab before the keyword, or a tab after it | f1l (`<tab>BRANCH`, `W 1` added), f2e, f2f, f2g, f3h | the line is skipped. f1l: the entry is a leaf with its $W$. f2g (`W` $2^{58}$, then `<tab>W 21`): it uses $2^{58}$ | the line is read. f1l: a `BRANCH` entry. f2g: it uses 21 |
| a carriage return at the end of a line | f3i | read as 21, accepted | format error, exit 2 |
| $W=2^{63}$ | f3j | read as $2^{63}-1$; refused here by (C2) | invalid |

None of the 29 streams is accepted with a wrong bound. What the cases show is that "invalid 0" bounds the $W$ that `treecheck2p` used only for a stream whose lines have the forms of the generator: keyword in the first column, one space, plain decimal identifiers, no `SYM` line. The structure agent states the same condition (its Section 3.1, "What follows for the tie").

### 6.2 The generator cannot write these forms

[read from code: `nclose.cpp` of `designs/tests/ladder-runner-packet.zip`, sha256 `4740ab3e7045e69a…`] The certificate stream is opened in line 114 (a copy of standard output; standard output itself is redirected to standard error there). A search for `fprintf`, `fputs`, `fputc`, `fwrite`, `putc` finds seven lines that write to it; the others write to standard error (lines 110, 112, 115, 119, 186):

| lines | text written | entry |
|---|---|---|
| 92 to 94, `writeLeaf` | `NODE %d\nblk %s\nW %lld\n`; per free direction and sign at most one line `w %d %c` with ` %d:%d` for each pattern with a positive weight; `sumPstar %lld\nN %lld\n` | leaf of (D) |
| 102 | `NODE %d\nblk %s\nW 1\n` | complete partition |
| 96, `certDfs` | `NODE %d\nblk %s\nBRANCH %d %d\n` | inner node |
| 101 | `NODE %d\nblk %s\nRULEP %d %d %d %d %s %d %d\n` | leaf of (P), only with `--ruleP2` |
| 95, `writeR` | `NODE %d\nblk %s\nRULER %d %d %d %d %zu`, ` %d` per direction, `\n` | leaf of (R), only with `--ruleR` |

They are called from lines 124 (root closed at the node), 128 (root closed by (R)) and 150 (the tree; the recursion is in lines 104, 105, 107), in one thread. Each of the five begins with its own `NODE` line, so an entry of the stream is one of the five kinds. Hence: a `W` line occurs only in the first two kinds, which have no other rule line; each of them has exactly one `W` line; the line is `W `, the decimal form of a 64-bit number that is a sum of round numbers (`fpbound.hpp`, lines 43 and 51) or `1`, and the end of the line; `SYM` is never written (the option `--sym` is "exploration only: no certificate output", comment in line 160); the identifiers are the values of an `int` counter that starts at 0 (lines 98, 150), written with `%d`. The 1,306 commands have the options `--ruleP2 --classp` (1,032 roots), `--ruleP2 --classfirst` (2) or none (272), never `--ruleR` [log: `ladder.tsv`]. This is the list of the structure agent's Section 3.2; I confirm it as the author of `nclose.cpp`.

### 6.3 The count in the 1,306 streams

[measured: the pass of Section 3.4, scanner `wscan`] Totals over all 1,306 streams of the counters that concern the forms, all 0: `second_W_in_entry` (a second `W` line before the next `NODE` line); `W_unreadable` (a `W` line that is not exactly `W`, one space, digits, with a value below $2^{63}$); `other_lines` (a line that does not begin in its first column with `NODE`, `blk`, `W`, `w`, `N`, `sumPstar`, `BRANCH`, `RULEP`, `RULER` or `SYM` and one space); `SYM` lines; `RULER` lines; empty lines; lines with a tab or a carriage return; `w_lines_unreadable` (a weight line that is not exactly `w`, a direction, a sign and pairs `z:v` separated by single spaces); `N` and `sumPstar` lines that are not a keyword and a plain number; block strings that are not 126 characters of block names in canonical form; a `W` line before the `blk` line of its entry; a weight line before the `W` line. The complete list with its totals is in Section 3.4.

**What `wscan` does not count:** an entry with a `W` line and a `BRANCH` or `RULEP` line (form 1), directly; the form of the `NODE`, `BRANCH` and `RULEP` lines after the keyword, so an identifier that is not a plain number; leading zeros; two `blk` lines in one entry; repeated identifiers or block strings. In `wforms.log` it sees 20 of the 29 changed streams and not f1a to f1f, f1j, f1k, f3e.

**Form 1, indirectly** [measured, with a record of `treechk6`]: in 1,306 of the 1,306 streams the number of `NODE` lines equals the number of `W`, `BRANCH`, `RULEP`, `RULER` and `SYM` lines together, and the number of `blk` lines equals the number of `NODE` lines. With no second `W` line, the rule lines are as many as the entries. By the records of `treechk6` every block string of each stream was used by its walk and the root was closed [carried: `verification2/checker-W-range.md`, Section 4, `record_totals.log`; the structure agent's `fleet_records.py` found the same], and by its source a node is closed only through a rule line of its entry. So every entry has at least one rule line, hence exactly one, and no entry has a `W` line together with another rule line. This rests on `treechk6` for "at least one".

**Form 1 and the rest, directly:** `wscan2.cpp` (new; in the zip) reads a stream strictly against the five kinds of Section 6.2: every line (keyword, single spaces, plain numbers without leading zeros, nothing after the last field), every entry (exactly one kind, the lines in the order written, the identifier of the rule line equal to that of the `NODE` line, identifiers increasing by 1, no block string twice, weight lines only for free directions, no direction and sign twice, no pattern twice in a line, weights between 1 and $W$). In `wforms.log` it sees 29 of the 29 changed streams and nothing in the base stream. It was in the pipe for all streams of claim C11 (Section 8.3: no deviation). A second pass over all 1,306 streams with `wscan2` in the place of `wscan` (the same driver, `wscan_all.py`) was started on my machine at 00:10 UTC on 19 Nov, when the pass of Section 8.3 had ended (about 70 minutes); its result is not in this note and will be a separate page, `designs/treecheck2p-W-range-pass2.md`.

Other counts [carried]: the structure agent scanned 1,186 of the 1,306 streams (all with the fleet's byte count and sha256) with a scanner of its own and found every line of the generator's forms and every entry with exactly one of `W`, `BRANCH`, `RULEP` (its Section 7; its scanner is also called `wscan.cpp` and is another program than mine). Verifier 2's scan of all 1,306 was running when version 1 of this note was written (18 Nov).

## 7. The earlier checkers `treecheck` and `treecheck2`

`treecheck2p` grew out of two earlier programs of mine, which read trees of claims C10 and C11. They have the same defect and the same range.

### 7.1 The programs

| program | source, sha256 | in | compile line of the package | binary built today, sha256 | read (Section 8) |
|---|---|---|---|---|---|
| `treecheck` (reads whole files) | `treecheck.cpp` `b503a47a1b2658c76dfd3533ba45b8fe57f48186b598c1a5abe3da5355005940` | `structure-theorem-data.zip`, `universal-node-trees-v1.zip`, `-v2.zip`, `theoremE-trees-final.zip` (all under `designs/tests/`) | `g++ -O2 -std=c++17` (`structure-theorem-data.zip`, `BUILD.txt`); `g++ -O2` (`universal-node-trees`); `g++ -O2 -fopenmp` (`theoremE-trees`) | `8ead014b632ec18c…`; `2fe6b9e42188509c…`; `705b5b299a110015…` | C10: the reductions agent's tree of class (ii) and its 128 files of the twisted nodes |
| `treecheck2`, first stream version | `treecheck2.cpp` `b06bd2021e4b2cf1c55405a67d2143f3733217df944f65452653307395a50a5a` | `universal-node-trees-v2.zip` | `g++ -O2 -fopenmp` | `43c7c30ed83abfbf…` | C11: the 5 UV class nodes |
| `treecheck2`, the same; it differs from the line above only in the forms of root lines that `--roots` accepts | `treecheck2.cpp` `0b94d405d6a79146fcd1382171a46e9748d22c1d0eff33db973b1f1e9cbf3f2f` | `kindD-sample-certificate.zip` | `g++ -O2 -fopenmp` | `81e255f2970b5066…` | no claim (a sample of four certificates) |
| `treecheck2` with rule (R) | `treecheck2.cpp` `5c7401073c7f68a42a69724388c6ce8d2d87cd9e8515592a7f5daa0484bbba9e` | `theoremE-trees-final.zip`, `kindD-ruleR.zip` | `g++ -O2 -fopenmp` | `c21d7b1d13361fab…` | C11: the 104 E roots, my 38 D children |
| `treecheck2p` | `treecheck2p.cpp` `10ae98b7628c5110…` | `ladder-runner-packet.zip`, `level7-D-children.zip` | `setup.sh` | `6e6d83a6a580f1d6…` | C12: the 1,306 roots |

The binary hashes are those of `designs/paper-trees.md`, Section 8 [tested: built again today, `wold.log`, header]. Full values: `SHA256SUMS` of the zip and `wold.log`.

### 7.2 The crafted streams

[tested: `wold.py`, `wold.log`] The battery of Section 1 (families 1 to 4: no weights; real certificates multiplied by a factor; crafted entries; numbers that do not fit and thresholds), 1,502 cases, for seven binaries: `treecheck` in its three builds, the three versions of `treecheck2`, and `treecheck2p` beside them. The expectation of every case is computed in Python integers from the written rule.

| stream (in `streams/`) | threshold | `treecheck` (3 builds) | `treecheck2` (3 versions) | `treecheck2p` | exact evaluation |
|---|---|---|---|---|---|
| `false_empty_node.txt`: the empty node, $W$ = every weight = 219,604,096,115,589,899 on all 63 directions | 3921/1 | ACCEPTED, prints "largest leaf bound -6000/658812288346769697 = 3920.000000" | the same | the same | (C2) fails; the statement is false (a pair-free partition has 4725) |
| the same | 3920/1 | refused | refused | refused | |
| the same, with `--roots` and the node as the expected root | 3921/1 | ACCEPTED | ACCEPTED | ACCEPTED | |
| `false_node_01.txt`: the node `01` and 124 dots, $W$ = every weight = 167,359,573,249,381,011 | 4673/1 | ACCEPTED (4672.592593) | the same | the same | (C2) fails; false |
| the same | 4672/1 | refused | refused | refused | |
| `false_structure_agent.txt`: the structure agent's stream (empty node, $W=2^{58}$, weight $2^{58}$ for both signs of directions 1 to 47) | 4240/1 | ACCEPTED (4240/1) | the same | the same | (C2) fails; false |
| the same | 4239/1 | refused | refused | refused | |

The empty node with the weight $W$ on $m$ directions, for nine values of $W$ and $m=1,\dots,63$, at 5039: each of the seven binaries accepts the same 49 of the 567 streams ($W=2^{58}$: $m=33$ to 47; $2^{59}$: 14 values; $2^{60}$: 12; $2^{61}$: 8; none for $2^{40}$, $2^{56}$, $2^{57}$, $2^{62}$, $2^{63}-1$), and the 64-bit model of `wlib.py` predicts all 567 verdicts of each. Totals of the battery, the same for all seven: 56 false acceptances and 77 false refusals in 1,502 cases; real certificates multiplied by a factor are judged right in all 618 verdicts inside the range $126\cdot2^kW\le2^{63}-1$, and outside it only refused wrongly, never accepted wrongly. The three builds of `treecheck` do not differ in any case.

### 7.3 The range

[read from code] The certificate check is the same text in the five sources. From `ll sumP = 0;` to `sumMin += best; }` the three versions of `treecheck2.cpp` and `treecheck2p.cpp` are identical character by character after comments and white space are removed; `treecheck.cpp` has the same statements and differs there only in how it stores the text of an error (`lines_old.py`, `lines_old.log`). The lines:

| | (C1) | $W\ge1$, $k\le20$ | `sumP` | (C2), 64-bit | sums of the minimum, 64-bit | $N$, 128-bit | bound | comparison, 128-bit | `W` read | threshold read |
|---|---|---|---|---|---|---|---|---|---|---|
| `treecheck.cpp` | 28 | 24 | 32, 33 | 34 | 36 to 40 | 41 | 43 | 44 | 66 | 58 |
| `treecheck2.cpp` `b06bd202…` | 28 | 25 | 31, 32 | 33 | 34 to 38 | 39 | 41 | 42 | 77 | 58 |
| `treecheck2.cpp` `0b94d405…` | 29 | 26 | 32, 33 | 34 | 35 to 39 | 40 | 42 | 43 | 78 | 59 |
| `treecheck2.cpp` `5c740107…` | 31 | 28 | 34, 35 | 36 | 37 to 41 | 42 | 44 | 45 | 99 | 80 |
| `treecheck2p.cpp` | 35 | 32 | 38, 39 | 40 | 41 to 45 | 46 | 48 | 49 | 137 | 118 |

**Lemma W for the earlier programs.** Lemma W of Section 2.2 holds word for word for `treecheck` and for each of the three versions of `treecheck2`, with the line numbers of this table in the place of those of `treecheck2p`: for an entry with a block string of 126 characters `.`, `0` to `9`, `a` to `z`, at most 20 block names, no half-placed direction, $W\ge1$ as the program has read it, a threshold with $1\le\text{NUM}<2^{63}$ and $1\le\text{DEN}<2^{55}$, and
$$126\cdot2^k\cdot W\le2^{63}-1,$$
every integer that `checkCert` computes is the integer of `reductions/d6-light.md`, Section 4a.2, and the entry is accepted as a leaf of rule (D) if and only if (C1) and (C2) hold for the weights read and $3360+\frac{80N}{3\cdot2^kW}\le\tau$. *Proof.* The proof of Section 2.2 uses only the statements of the columns of the table, which are the same statements in each source, and the order of the tests: (C1) is tested before the sums are formed in each of them. $\square$

Differences that do not touch the lemma [read from code]: `treecheck` reads `W` and the directions with the C++ stream operator and the pattern numbers with `atoi` (lines 66, 69); it tests that every block string is canonical before any certificate is evaluated (line 71), so the index problem of Section 1.4 with a character that is not a block name does not arise there. The versions of `treecheck2` read as `treecheck2p` does. Rule (R) in the version `5c740107…` is the function `checkR` of `treecheck2p`, character by character [tested: comparison of the two sources].

### 7.4 Limits of the earlier programs

[tested: `wold.log`, family 4]

- The threshold is not validated in any of them: a denominator 0 or a negative one accepts; with NUM $=2^{63}-1$ and DEN $=2^{58}$ or $2^{60}$ a certificate with bound 4723.35 is accepted at "32" and "8".
- `treecheck` only: **a file that cannot be opened is skipped without a message** (line 60), and if no file was read the program prints `files 0; valid at TAU = …: 0; …` and `RESULT: ALL FILES VALID`, exit code 0. With `--roots` a missing file shows as "expected nodes without a file". So for a run of `treecheck` the count in the line `files …` must be read together with the result line (Section 8.1 does). The versions of `treecheck2` and `treecheck2p` print `FAIL …: cannot read` and count the file.
- A pattern number written as $z+2^{32}$ is read as $z$ in all of them; a direction written as $a+2^{32}$ is read as $a$ by the versions of `treecheck2` and refused by `treecheck`.
- Lines with an unknown keyword are skipped in all of them [read from code].

## 8. Per claim: the runs of my checkers, their thresholds, their streams

Every run of the chain in which `treecheck`, a version of `treecheck2`, or `treecheck2p` read trees (claims C10, C11, C12 of `paper/outline.md`; the roles are those of `designs/paper-trees.md`, Sections 3 to 5). Cells are tagged: [tested] run today; [records] read today in a stored file, which is named; [code] read in a source or script; [not known].

### 8.1 The runs

| claim | trees | program | stored output of the run of record | files read | roots matched | result line | run again today |
|---|---|---|---|---|---|---|---|
| C10, R3 | the reductions agent's tree of class (ii) at 4725, one file | `treecheck`, source `b503a47a…`, compile line of `BUILD.txt` (binary `8ead014b…` when built today) | `treecheck_typeB_split.out` in `designs/tests/structure-theorem-data.zip`, 462 bytes, sha256 `a1ae31ebdc2510edc42f8db1f0dbcf2f06020a3d5f4ef3111b3ec46120070fc0` | `files 1; valid at TAU = 4725/1: 1` [records] | none by the program: the command has no `--roots`, and the root is the first entry of the file [records: `BUILD.txt`]. Today: the block string of that entry is one of the 384 nodes of type B that my program `typeB` built from the definition [tested: `c10_root.log`] | `RESULT: ALL FILES VALID`; 401 inner nodes, 12,523 leaves, largest leaf bound 2168770/459 [records] | yes, on the file of the shared folder: the same output apart from the path of the file [tested: `c10_root.log`] |
| C10, R4 | the reductions agent's 128 files of the twisted nodes at 4725 | the same | `treecheck_twisted.out` in the same zip, 441 bytes, sha256 `1f00a3b130b587656a5c8917362f472e8e2ab57e4505a5ccd6042b6c1bf2cdd9` | `files 128; valid at TAU = 4725/1: 128` [records] | `roots: 128 nodes expected; files whose root is one of them (each counted once): 128; files with another or a repeated root: 0; expected nodes without a file: 0`; the expected nodes are my own list `twisted_nodes_designs.txt` [records] | `RESULT: ALL FILES VALID`; 336 inner nodes, 6,880 leaves, largest leaf bound 42520/9 [records] | yes: the same output [tested: `c10_root.log`] |
| C11, (T19) | my certificates at 4725 of the 14 pair class nodes and of the node $N_3$, as 15 files | `treecheck`, source `b503a47a…` (binary `2fe6b9e4…` today) | `logs/check15.out` in `designs/tests/universal-node-trees-v2.zip`, 520 bytes, sha256 `41a45b01433895d8abf810cca98be0db874c9ae82e7cab3319f83f096eaa7e49` | `files 15; valid at TAU = 4725/1: 15` [records] | `roots: 15 nodes expected; … : 15; … : 0; … : 0`; the expected nodes are `nodes/roots15.txt` of the zip, the 14 node lines of `structure/pair-classes.zip` and the line of $N_3$ [records] | `RESULT: ALL FILES VALID`; 4,614 inner nodes, 168,161 leaves, largest leaf bound 4725/1 [records] | yes, today, on the 13 stored files and on the files of the classes 3 and 4 written again (byte count and sha256 of the README of the zip): the output has the four lines of the stored one, character for character [tested: `pc_rerun.log`, `pc_rerun_checkers.log`] |
| C11, (T19) | my certificates of the 5 UV class nodes at 4725, as 5 files | `treecheck2`, source `b06bd202…` (binary `43c7c30e…` today) | `logs/check_uv.out` in `designs/tests/universal-node-trees-v2.zip`, 487 bytes, sha256 `79e16b2717d081961937d3d1ea688c3dc8dcb070340892e4eb15b5fda7b312a7` | `files 5; valid at TAU = 4725/1: 5` [records] | `roots: 5 nodes expected; … : 5; … : 0; … : 0` [records] | `RESULT: ALL FILES VALID`; 12,667 inner nodes, 475,303 leaves [records] | yes, all 5 as streams (Section 8.3) [tested] |
| C11, (T80) | my certificates of the 104 E roots at 4725: the 72 that are stored as files | `treecheck2` with rule (R), source `5c740107…` (binary `c21d7b1d…` today) | `logs/treecheck2_small.txt` in `designs/tests/theoremE-trees-final.zip`, 591 bytes, sha256 `3936312c07b650d635971ed38be70c37e4c8b048bbe4e0ea18117d13575e6278` | `files 72; valid at TAU = 4725/1: 72` [records] | `roots: 72 nodes expected; … : 72; … : 0; … : 0` [records] | `RESULT: ALL FILES VALID`; 59 inner nodes, 2,732 leaves [records] | yes, all 104 as streams [tested] |
| C11, (T80) | the same: the 32 streams that are not stored (ET, the 30 ED children, EQ 0) | the same program, in the pipe of `pipe_root.sh` | **the lines printed by the checker were not stored**; `tableE.tsv` of the zip has the word `VALID` in its column `treecheck2` for each of the 104 roots [records] | not recorded [not known]; by the script, one stream on standard input per call [code] | not recorded [not known]; by the script, `--roots` with the line of the root [code] | not recorded beyond the word in the table | yes, all 104 today with the complete output kept: for each, `files 1; valid at TAU = 4725/1: 1`, 1 expected root matched, `RESULT: ALL FILES VALID` [tested: `c11_rerun_checker.log`] |
| C11, (T178) | my certificates of 38 D children at 4725 (not stored, except six small ones) | the same program, in the pipe of `pipe_child.sh` | **not stored**; `table38.tsv` of `designs/tests/kindD-ruleR.zip` has the word `valid` in its column `treecheck2` for each of the 38 [records] | not recorded [not known]; one stream per call [code] | not recorded [not known]; `--roots` with the line of the child [code] | not recorded beyond the word in the table | yes, all 38 today with the complete output kept, as above [tested] |
| C12 | the 1,306 roots at the five thresholds | `treecheck2p`, source `10ae98b7…`, binary `6e6d83a6…` [records: header of each of the 24 fleet files] | the `ROOT` lines of the 24 files `ladder_part_P.txt` in `designs/tests/ladder-results/`. The output of the checker itself was not kept. The driver wrote "checker VALID" into a `ROOT` line only if that output had the line `valid at TAU = NUM/DEN: 1` with the numbers of `ladder.tsv`, the line `roots: 1 nodes expected; … : 1; … : 0; … : 0`, the line `RESULT: ALL FILES VALID`, the expected number of exempt leaves, and if all exit codes were 0 [code: `run_part.py`, lines 57 to 61] | 1 per run, by that test; 1,306 `ROOT` lines have "checker VALID" [records] | 1 of 1 per run, by that test | required by that test | 61 roots (`designs/paper-trees.md`, Section 3.7) |

Two further runs are stored and are not the run of record of a claim. `treecheck` on the 72 stored E files (`logs/treecheck_small.txt` of `theoremE-trees-final.zip`: `files 72`, 72 roots matched). `treecheck2`, first stream version, on the full files of the pair classes 3 and 4 and of the UV class 0, one call per file, without `--roots` (`logs/check_large_tc2.out` of `universal-node-trees-v2.zip`, 1,682 bytes, sha256 `ca56b8b317478058322a71e223d6f124cc0afd3435ed23c8c2f2407f68feffc5`): each call has `files 1; valid at TAU = 4725/1: 1` and `RESULT: ALL FILES VALID`, with 1,011 and 41,183, 3,400 and 121,491, 12,665 and 475,249 inner nodes and leaves [records]. These three files are among the 15 and the 5 of the rows above, where the roots were tested.

**Correction of version 1.** Version 1 of this note said in this place that the run of `treecheck` on the 15 trees of the pair class nodes and $N_3$ (`logs/check15.out`) is not a run of a claim and that the paper does not use these trees. That was wrong. The 14 pair class nodes are roots of statement (T19) of claim C11 (the definition of the tree statements at 4725 in Appendix H of the paper; Appendix J, paragraph "(T19)", which gives the counts 4,614 and 168,161 of these 15 files), and the run is the first row of C11 in the table above. $N_3$ is not a root of (T19); its file is the fifteenth of the same run. Found when I compared this note with version 2 of `paper/outline.md` and with Appendix J.

So for `treecheck` the three runs of C10 and C11 show the count of files read in their stored output (1, 128 and 15), and the silent skipping of a file (Section 7.4) did not occur there.

### 8.2 The thresholds

| runs | threshold given to the checker | where it is recorded |
|---|---|---|
| C10, both runs | `4725 1` | printed by the program, `valid at TAU = 4725/1`, in the two stored outputs; the command lines of `BUILD.txt` [records] |
| C11, (T19), the 15 files of the pair class nodes and $N_3$ | `4725 1` | `valid at TAU = 4725/1` in `logs/check15.out` [records] |
| C11, (T19), UV | `4725 1` | `valid at TAU = 4725/1` in `logs/check_uv.out` [records] |
| C11, (T80), E, the 72 files | `4725 1` | `valid at TAU = 4725/1` in `logs/treecheck2_small.txt` [records] |
| C11, (T80), E, the 32 streams; C11, (T178), D, the 38 streams | `4725 1` | the literal `4725 1` in `pipe_root.sh` and `pipe_child.sh` [code]; the line printed at the time was not stored [not known]; the rerun of today has `valid at TAU = 4725/1` in each of its 147 outputs [tested] |
| C12 | TT and UV: 98410111/20832; $\bar Q\bar Q$: 32802409/6944; D: 264553/56; E: 98417321/20832; F: 787352267/166656 | `ladder.tsv`; the driver compared the line printed by the checker with these numbers (line 58) [code]; the threshold stands in the `ROOT` line, in the `CHECKER2` line and in the record of `treechk6`, equal in all three for 1,306 of 1,306 roots [records: `records.log`] |

All of them satisfy $1\le\text{NUM}<2^{63}$ and $1\le\text{DEN}\le166{,}656<2^{55}$, the hypothesis on the threshold in Lemma W.

### 8.3 The streams

**C11, written and checked again today** [tested: `c11_rerun.py`, `c11_rerun.log`, `c11_rerun.tsv`, `c11_rerun_checker.log`, `c11_summary.log`]. For each of the 147 roots the generator of its package wrote the stream again (binaries built today from the zips with the compile lines of the packages); the same bytes went to a sha256 and a byte count, to `wscan`, to `wscan2`, and to the checker of the package, called as at the time (`4725 1 --threads 1 --roots <line of the root> -`). Four pipes at a time, from 22:49 UTC on 18 Nov to 00:09 UTC on 19 Nov, 4,809 s of wall time.

| family | roots | byte count equal to the table of the package | sha256 equal | bytes | checker: `files 1`, `valid … 4725/1: 1`, root matched, `ALL FILES VALID`, all exit codes 0 | inner nodes | leaves of (D) | leaves of (R) | entries with $W$ | largest $W$ | largest weight | most blocks at an entry with $W$ | largest $126\cdot2^kW$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| the 104 E roots | 104 | 104 | 104 | 65,731,433,923 | 104 | 77,632 | 4,295,114 | 0 | 4,295,114 | 8,256 | 8,256 | 13 | 1,065,222,144 |
| my 38 D children | 38 | 38 | 38 | 15,871,957,533 | 38 | 55,428 | 2,181,770 | 100 | 2,181,770 | 8,256 | 8,256 | 11 | 300,367,872 |
| the 5 UV class nodes | 5 | 5 | 5 | 2,771,241,453 | 5 | 12,667 | 475,303 | 0 | 475,303 | 8,128 | 8,128 | 10 | 230,307,840 |
| **all** | 147 | 147 | 147 | 84,374,632,909 | 147 | 145,727 | 6,952,187 | 100 | 6,952,187 | 8,256 | 8,256 | 13 | 1,065,222,144 |

`wscan2` finds each of the 7,098,014 entries of the 147 streams to be exactly of one of the five kinds of Section 6.2: 145,727 inner nodes, 6,952,187 leaves of (D) with their `sumPstar` and `N` lines, 0 complete partitions (`W 1` alone), 100 leaves of (R), none of (P). All its counters of deviations are 0 in all 147 streams: no line off its form, no entry with a `W` line and another rule line, no second `W` line, no `W` line that is not `W`, a space and a plain number, no `SYM` line, no identifier out of order, no block string twice, no weight line for a direction that is not free, no direction and sign twice in an entry, no pattern twice in a line, no weight of 0 or above $W$. The counters of `wscan` that must be 0 are 0 as well, and in each stream the number of `NODE` lines is the number of rule lines. Sum of the times of the 147 pipes: 19,228 s.

**C11, (T19): the 15 files of the pair class nodes and $N_3$, read again** [tested: `pc_rerun.py`, `pc_rerun.log`, `pc_rerun.tsv`, `pc_rerun_checkers.log`, `pc_rerun_treechk6.log`]. Thirteen of the 15 files are stored in `designs/tests/universal-node-trees-v2.zip` (21,111,302 bytes together); my unpacked copy has, for all 39 files, the sha256 of the members of the zip and of its `SHA256SUMS`. The files of the pair classes 3 and 4 were written again with the commands of the README of the zip (`./nclose nodes/pair_classes.nodes.txt 4725 1 --line 3 --rounds 128 --cert OUT`, and the same with `--line 4`): 459,911,018 and 902,896,933 bytes with the sha256 of the README, and without their weight lines they have the sha256 of the two stored skeletons. The 15 lines of `nodes/roots15.txt` are, as block strings, the 14 lines of `nodes/pair_classes.nodes.txt` and the line of `nodes/N3.node.txt`. On the 15 files (1,383,919,253 bytes), from 23:53 to 23:59 UTC on 18 Nov, 354 s of wall time, while the pass over the 147 streams was still running: `treecheck` as in the run of record, one call with `--roots nodes/roots15.txt`: the four lines of `logs/check15.out`; `treecheck2` (first stream version) in one call with the same root file: `files 15; valid at TAU = 4725/1: 15`, 4,614 inner nodes, 168,161 leaves, 15 expected roots matched, none foreign, none missing, `RESULT: ALL FILES VALID`; `wscan` and `wscan2` on each file: 172,775 entries, each exactly of one of the kinds of Section 6.2 (4,614 inner nodes, 168,161 leaves of (D) with their `sumPstar` and `N` lines, 0 complete partitions, none of (R) or (P)), all counters of deviations 0 in all 15 files; and `treechk6` (Section 8.4).

**All sets.**

| set of streams | stored | byte count and sha256 as recorded | reproduced today | largest $W$ | largest weight | most blocks at an entry with $W$ | largest $126\cdot2^kW$ | a checker of Verifier 2 without the defect (`treechk2` to `treechk6`) on the same bytes, and its record |
|---|---|---|---|---|---|---|---|---|
| C10: the tree of class (ii) | yes, `reductions/typeB-split-tree-4725.zip` | 76,220,960 bytes, sha256 `3f57c640d73168f554015239adaa391154e34bb18f0e412cc94135c644e707cd` [records: `verification2/structure-theorem-check.md`, line 4, of 12 Nov, and `designs/paper-trees.md`, Section 5, of 18 Nov; my record of 12 Nov and the stored output of `treecheck` have neither] | the member of the zip has this count and hash [tested] | 528 | 528 | 10 | 14,999,040 [tested: `stored_c10.log`] | `treechk6`, today, test T5 of `verification2/checker-W-range.md`: closed, 401 inner nodes, 12,523 leaves, read from the same zip; its log has no byte count or sha256 of the file [records: `v2rec/v2rec.log`]. (`treechk`, which read it on 12 Nov, has the defect.) |
| C10: the 128 files of the twisted nodes | yes, `reductions/twisted-nodes-4725.zip` | 11,729,580 bytes together; no hash per file was recorded at the time [not known]; the zip has sha256 `d50b13bb683cbeb3bd3ed5788974ea1308a74795ff120a7fe43b35ce784a5e64` today | the members of the zip of today [tested] | 528 | 528 | 7 | 2,128,896 [tested: `stored_c10.log`] | `treechk6`, today, T5: 128 of 128 closed, read from the same zip; one line for all, no record per file [records: `v2rec/v2rec.log`] |
| C11, (T19): the 14 pair class nodes and $N_3$ | 13 as files; the classes 3 and 4 only as skeletons without weights | the 13: `SHA256SUMS` of `universal-node-trees-v2.zip`; class 3: 459,911,018 bytes, sha256 `05f1de708422aadecba896a91b1694b090eac8c5b1608aa44e74c94b27f81f77`; class 4: 902,896,933 bytes, sha256 `8a38e02ba3678a5263c747307314e7b2711a016b81d5697f3585cb2e9898b17a` [records: README of the zip] | 15 of 15: the 13 stored files, and the classes 3 and 4 written again [tested] | 8,256 | 8,256 | 11 | 131,088,384 [tested: `pc_rerun.log`] | `treechk2`: the classes 3 and 4 on files that Verifier 2 wrote again, with these byte counts and sha256, closed (`logs/chk_c3.log`, `logs/chk_c4.log` of `verification2/universal-nodes-check-code.zip`); the 13 others closed (`logs/chk_small.log`, and `logs/chk_c0.log` for class 0), where the record names the files and has no byte count or sha256. Inner nodes and leaves in all 15 records are those of today, and the record says that the 14 node lines of my package equal those of the structure agent's zip [records: `pc_v2rec.log`] |
| C11, (T19): the 5 UV class nodes | classes 1 to 4 as files; class 0 only as a skeleton without weights | class 0: 2,771,102,452 bytes, sha256 `579321bb04552b794998c7441758bb7742334f67651cc29de59d1aeabfc71e64` [records: README of the zip]; classes 1 to 4: `SHA256SUMS` of the zip | 5 of 5 [tested] | 8,128 | 8,128 | 10 | 230,307,840 [tested] | class 0: `treechk2` and `treechk3` on a file that Verifier 2 wrote again, byte count and sha256 equal (`logs/chk_uv0.log` of `universal-nodes-check-code.zip`; `dtrees/big3.log` of `theorem-D-check-code.zip`); classes 1 to 4: `treechk2` closed all four (`logs/chk_uv1234.log`), the record names the files and has no byte count or sha256; its line and entry counts are those of the stored files [records: `v2rec/v2rec.log`] |
| C11, (T80): the 104 E roots | 72 as files; 32 not | `tableE.tsv` of `theoremE-trees-final.zip`: byte count and sha256 of all 104 [records] | 104 of 104 [tested] | 8,256 | 8,256 | 13 | 1,065,222,144 [tested] | `treechk5`: 104 of 104 records with the byte count and the full sha256 of `tableE.tsv`, all closed (`t80/collect_table.txt` of `verification2/theorem-E-check-code.zip`; 31 of them also in the zips of `verification2/e80-results/`) [records: `v2rec/v2rec.log`] |
| C11, (T178): my 38 D children | six small ones as files; the rest not | `table38.tsv` of `kindD-ruleR.zip`: byte count and sha256 of all 38 [records] | 38 of 38 [tested] | 8,256 | 8,256 | 11 | 300,367,872 [tested] | `treechk5`: 38 of 38 records with the byte count and the full sha256 of `table38.tsv`, all closed (`dtrees/prechk_*.txt` of `verification2/theorem-D-check-code.zip`) [records: `v2rec/v2rec.log`] |
| C12: the 1,306 roots | no | `ladder.tsv`, the `ROOT` lines, the `CHECKER2` lines, the records `NAME.chk` [records: `records.log`] | 1,306 of 1,306 (Section 3.4) [tested] | 8,256 | 8,256 | 13 | 2,064,642,048 [tested] | `treechk6`: 1,306 of 1,306 records with byte count and sha256, equal (Section 3.1) [records] |

`v2rec/v2rec.py` (written today, on my instructions, by a helper process that I started; I checked three of its records by hand against the zips) searches every zip under `verification2/` for records of these streams and compares byte counts and sha256 with my tables; `v2rec.tsv` has one line per stream and record. It found no unequal value. Thresholds in those records: 4725/1 wherever the record shows one. For the 15 files of the pair class nodes and $N_3$, which were not among the streams given to that search, `pc_v2rec.py` (mine, written for version 2) reads Verifier 2's four logs and compares them with the pass of Section 8.3.

**What follows.** In every stream or file that one of my checkers read for C10, C11 or C12 (the 15 files of the pair class nodes and $N_3$ are among them), and in the 250 stored streams of Section 3.5, $126\cdot2^kW$ is at most 2,064,642,048, a factor $4.5\cdot10^{9}$ below $2^{63}$. By Lemma W, for `treecheck2p` (Section 2.2) and for the earlier programs (Section 7.3), every evaluation of rule (D) in these runs was exact, and the thresholds satisfy its hypothesis (Section 8.2). The numbers are measured on the bytes themselves: for C10 on the stored files, for C11 on the 13 stored files of the pair class nodes and $N_3$ and on streams and files written again with the byte count and sha256 recorded at the time, for C12 on streams written again in the same way. From the generator alone [read from code, Section 3.2]: every stream of `nclose` with `--rounds 128`, the option of all commands of C11 and C12 (`pipe_root.sh`, `pipe_child.sh`, the README of `universal-node-trees-v2.zip`, `run_root.sh`), has $W\le8{,}256$; all versions of `nclose` used include the same `fpbound.hpp` (sha256 `49d126a84a0cc90e…`), call `fpBound` with the number of rounds of the command line in every call, and write a leaf with the statements of Section 6.2 (lines 87 to 94, 77 to 84 and 70 to 76 of the versions of the E trees, of rule (R) and of the class trees). The files of C10 come from the reductions agent's generator, which I have not read; for them the measurement is the only support from my side.

For the four sets of C11, `treechk6` read the same bytes today as well (Section 8.4).

Not covered: the runs of record of the 32 + 38 unstored streams of C11 left no output lines of the checker (Section 8.1); what is shown for them is the table of the package, the rerun of today on streams with the recorded byte count and sha256, and Verifier 2's records for the same bytes.

### 8.4 Second reading of the streams of C11 with `treechk6`

Ordered by the orchestrator. Every tree checker that read these trees at the time either has the defect of Section 1 (mine, and the reductions agent's) or is one of Verifier 2's earlier checkers, for which there is no written proof of what an acceptance means; `treechk6` has one (Proposition W of `verification2/checker-W-range.md`, read a second time by the structure agent) [carried: the orchestrator's message]. In the pass of Section 8.3 each of the 147 streams therefore went to `treechk6` as well: the binary built by `build.sh` of `verification2/ladder-check-packet.zip` (source sha256 `10f72917409d85c053cd266da128fd1f017432635dd2a02cfdee3dddb72d3a9c`, binary sha256 `730e944c27073b95a97f245ce8f70c965ab3ddeb4c2ada9685aadd1459e87085`, the values of the fleet build), unchanged, called as `treechk6 ROOTBLK 4725 1` with the stream on standard input and one thread; `ROOTBLK` is the block string of the root line of my package.

[tested: `c11_rerun.log`, `c11_rerun_treechk6.log`, `c11_summary.log`, `c11_treechk6.tsv`]

| family | trees | exit status 0 | `root closed: YES` | statement "$n_E=0$: every pair-free completion $P$ of the root has $13440H_6(P)\le4725/1$" | all of the checks below | entries with $W$ | of these invalid | valid but above the threshold | entries with `RULER` |
|---|---|---|---|---|---|---|---|---|---|
| the 104 E roots | 104 | 104 | 104 | 104 | 104 | 4,295,114 | 0 | 0 | 0 |
| my 38 D children | 38 | 38 | 38 | 38 | 38 | 2,181,770 | 0 | 0 | 100 |
| the 5 UV class nodes | 5 | 5 | 5 | 5 | 5 | 475,303 | 0 | 0 | 0 |
| **all** | 147 | 147 | 147 | 147 | 147 | 6,952,187 | 0 | 0 | 100 |

"All of the checks": exit status 0; the line "root given on the command line … equal to the first NODE of the stream: yes"; root closed; the statement line; invalid 0; above the threshold 0; failed nodes 0; children not found 0; every block string of the stream used by the walk; and the counts of `treechk6` (entries, entries with `BRANCH`, entries with $W$, inner nodes, leaves, nodes closed by (R)) equal to those of the checker of the package in the same pipe and to those of `wscan`.

`treechk6` read every format and every rule of these trees: (F) and (D) in all of them, and (R) in my D children (100 leaves of (R); its line "entries with R" has invalid 0 and above the threshold 0 for each tree). There is no tree it could not read, and the program was not adapted.

Per tree: `c11_treechk6.tsv` has the root, the root string given, the threshold, byte count and sha256 of the stream and whether they are those of the table of the package, the exit status, "root closed", the counts of the first output line (entries, with `BRANCH`, with $W$, invalid, above the threshold), the inner nodes, leaves and nodes closed by (R), the largest leaf bound, and the statement line. The complete output of `treechk6` for every tree is in `c11_rerun_treechk6.log`.

**The 15 files of the pair class nodes and $N_3$** [tested: `pc_rerun.log`, `pc_rerun_treechk6.log`, `pc_rerun.tsv`]. `treechk6`, the same binary, called in the same way with each of the 15 files on standard input (Section 8.3): exit status 0, `root closed: YES` and the statement line for 15 of 15; 168,161 entries with $W$, none invalid, none above the threshold; no entry with `RULER`; 4,614 inner nodes and 168,161 leaves, the numbers of `treecheck`; no failed node, no child missing, every block string of each file used; root given equal to the first `NODE` of the file for 15 of 15; per file the counts of `treechk6` (entries, entries with `BRANCH`, entries with $W$, inner nodes, leaves) equal those of `wscan`. Per file: `pc_rerun.tsv`; the complete output: `pc_rerun_treechk6.log`.

What this is and is not. It is a reading by `treechk6`, on my machine today, of streams that have the byte count and the sha256 recorded when my checkers read them (147 of 147), and of the 15 files of the pair class nodes and $N_3$ (13 stored ones; two written again with the recorded byte count and sha256). The root strings and the threshold on the command line are mine: the root is the line of the list of the package, and 4725/1 is typed in `c11_rerun.py`. That these roots are the nodes of the theorems on the pair classes, on the UV classes, and of Theorems D and E is claim C9 and the subject of Verifier 2's own runs on its own roots, not of this pass.


## 9. Files and hashes

`designs/tests/treecheck2p-W-range.zip`: 704,392 bytes, sha256 `aafb0d91cb4ec91444c6bab3b44a43ff3bff3b91ff80883cfe0212dda779c402`.

| file of the zip | what |
|---|---|
| `wtests.py`, `wlib.py`, `wtests.log` | the tests of Section 1 and their log |
| `streams/` | four crafted streams: `false_empty_node.txt`, `false_node_01.txt`, `false_structure_agent.txt`, `crafted_root_QQ_8_0.txt` |
| `wscan.cpp`, `wscan_all.py`, `wscan_all.log`, `wscan_all.tsv` | the scanner, its driver, its log and its line for each of the 1,306 roots |
| `scan_summary.py`, `scan_summary.log`, `scan_table.tsv` | the table of Section 3.4 and the table per root |
| `records.py`, `records.log`, `records.tsv` | Sections 3.1 to 3.3: the fleet records against `ladder.tsv`, root by root |
| `stored.py`, `stored.log` | Section 3.5 |
| `treecheck2q.cpp`, `q.diff`, `controls_q.sh`, `controls_q.log` | Section 5 |
| `wforms.py`, `wforms.log`, `forms/` | Section 6.1: the base stream, the 29 changed streams, and what the two checkers and the two scanners do with them |
| `wscan2.cpp` | the strict scanner of Sections 6.3 and 8.3 |
| `wold.py`, `wold.log`, `lines_old.py`, `lines_old.log` | Section 7: the battery for the earlier checkers; the line numbers in the five sources |
| `c11_rerun.py`, `c11_rerun.log`, `c11_rerun.tsv`, `c11_rerun_checker.log`, `c11_rerun_treechk6.log`, `c11_summary.py`, `c11_summary2.py`, `c11_summary.log`, `c11_table.tsv`, `c11_treechk6.tsv` | Sections 8.3 and 8.4: the streams of C11 written and checked again; the complete output of the checker of the package and of `treechk6` for each root; the tables per root. The tables were written by `c11_summary2.py`: the script `c11_summary.py` of version 1, which is in the zip unchanged, with two changes that its first lines name (it does not require the line "largest leaf bound" of `treechk6` for a tree without an entry with $W$, as the two D children DD 120/0 and DD 120/1 that rule (R) closes at the root; and it requires five exit codes 0 per pipe, not four) |
| `pc_rerun.py`, `pc_rerun.log`, `pc_rerun.tsv`, `pc_rerun_checkers.log`, `pc_rerun_treechk6.log`, `pc_v2rec.py`, `pc_v2rec.log` | Sections 8.1, 8.3 and 8.4: the 15 files of the pair class nodes and $N_3$ read again; the complete output of `treecheck`, `treecheck2` and `treechk6`; the table per file; Verifier 2's records for these files |
| `stored_zips.py`, `stored_c10.log`, `c10_root.py`, `c10_root.log` | Sections 8.1 and 8.3: the files of C10 |
| `v2rec/v2rec.py`, `v2rec/v2rec.log`, `v2rec/v2rec.tsv` | Section 8.3: the records of Verifier 2's checkers for the streams of C10 and C11 |
| `README.txt`, `SHA256SUMS` | |

Files of the shared folder used, sha256 recomputed today:

| file | bytes | sha256 |
|---|---|---|
| `designs/tests/ladder-runner-packet.zip` | 226,509 | `5172413c21dde53d5b7237738092699470f7beaf41db1e16d87c04b51207381c` |
| `verification2/ladder-check-packet.zip` | 188,117 | `7f57948ae8a30c12b031233afeadfffce6a61757e54e75255e1f25447fe6e0d9` |
| `designs/ladder-certified-build.md` | 14,781 | `0d0f650cff0cf50a5c4182625813ccd8d3be36ff16c1df6b4a648e91996b1335` |
| `designs/paper-trees.md` | 92,112 | `92af31fbbb10b3b74644f16562a661c86798b26c164a84bd6d22a26002464f43` |
| `designs/tests/treecheck2p-controls.zip` | 21,758 | `30dc1ce0a048acd4d9173e236b7c686ec59f146e61d82c84f7e7bcb2d780e727` |
| `designs/tests/structure-theorem-data.zip` | 675,004 | `4e4a6b8f6b6624e0137cff161c721b0bb3eb7225fa644ee5f261a5a3127ecd07` |
| `designs/tests/level7-plateau-trees.zip` | 632,135 | `12456822007bf48b8fe7f91a93dc2128514b8cac83c162dcff1398ab8cea2406` |
| `designs/tests/kindD-ruleR.zip` | 691,880 | `4cfb29dec3474999745ce022c0ebb1757fae23802551dad4b6603ab7eb9ef538` |
| `designs/tests/universal-node-trees-v2.zip` | 10,502,860 | `3dec380487160797e5341bcf79e9e6b9eaba3f8c3a6e3ecfdfe4254212b1d322` |
| `designs/tests/theoremE-trees-final.zip` | 4,941,093 | `e3d0bb2ebd24e4bc4a682afba15d1573ee33d7219ae59d13b95250cfed875c5d` |
| `designs/tests/ladder-collection.zip` | 94,671 | `70986c4ba99f562ce3bd36ee78402be2b736722872e82c2d733c85885fe8e1d2` |
| `paper/checks/checker-W-defect.zip` | 9,311 | `f9daebfa47c0dde55cecadf15ea00cd71946e39581ebfd2c736841fc3b38a547` |
| `reductions/d6-light.md` | 83,830 | `7226b223f0e67d67200375e5326b0999f0966668dc6869db3b3eace4d2212406` |
| `reductions/rule-P-record.zip` | 8,003 | `1e8ccf3fe6e5d63d81aac35dfff8336c68444d26743c03a4556ac3083963536a` |
| `verification2/ladder-trees-check.md` | 12,399 | `aa07c05037504bead4aad6bcd09a7a7386cccb702a2b08032a8c1626be25232a` |
| `structure/tree-checkers-reading.md` | 44,990 | `bef396b6cda8097670b0114cf506c715f51bca8f938b27af132d1ce0a2337212` |
| `verification2/checker-W-range.md` | 37,672 | `7fd28362e9de2234da7f227a1eb587b847e265c9edc34950aa312cbd4f274033` |
| `verification2/checker-W-range.zip` | 303,396 | `866321230a425eebc1df66a60a17108bd85c28240d8ac8e4a422a4457417ae7e` |
| `reductions/typeB-split-tree-4725.zip` | 9,194,240 | `c42e8df3c1e776dd4e0d69850f8ecc20b50b96ade0b450cb5b5cbd39d343a659` |
| `reductions/twisted-nodes-4725.zip` | 654,313 | `d50b13bb683cbeb3bd3ed5788974ea1308a74795ff120a7fe43b35ce784a5e64` |
| `designs/tests/kindD-sample-certificate.zip` | 132,988 | `42232d751c2c8eff1b32e701eb21af4179bf9457fec2a5066d4a61d3579115cb` |
| `verification2/structure-theorem-check.md` | 28,460 | `147eb33e33bfb780e4444e56a9f9cc4ec1edaf2d418836833889a827a9ca1c57` |
| `verification2/theorem-E-check-code.zip` | 176,367 | `86ab1b60a974dd50ff48a478782c037e6150dc8a36e3025ecdac7fb86245bdbb` |
| `verification2/theorem-D-check-code.zip` | 948,803 | `5a06aa8511563426ad3c33d7e5599f232de85fbfc402330e6867629718e5a9c8` |
| `verification2/universal-nodes-check-code.zip` | 148,462 | `681cc0996b484ff58e33766b6cc9031ce23ac07077c8e56da3545d471fa69f59` |

The 48 files of `designs/tests/ladder-results/` were read by `records.py`; their sha256 are in `designs/ladder-certified-build.md`, Section 2.

| statement | tested | read from code | measured or log | assumed |
|---|---|---|---|---|
| `treecheck2p` accepts false bounds for huge weights | yes (Section 1.1) | cause, lines 40 to 45 | | |
| no false acceptance without weights, or by multiplying a real certificate | yes, for the cases of Sections 1.2 and 1.3 | | | not proven in general |
| Lemma W | inside the range: 618 cases | yes, by the author | | that the C library and the compiler behave as the source says inside the range |
| rules (R), (P) have no arithmetic that can overflow | Section 1.5 | yes, by the author | | |
| $W\le8{,}256$, weights $\le W$, at most 16 blocks in every stream of the generator with `--rounds 128` | | yes, by the author | agrees with the scan | |
| `--rounds 128` in all 1,306 commands | | `run_root.sh`, line 19 | producer lines of the 1,306 records | that the runners ran the script of the packet (its sha256 is checked by `setup.sh`) |
| byte count and sha256 of the `ROOT` line are those of the bytes on the standard input of `treecheck2p` | the pipeline rerun today for 61 roots gave the fleet's values (`designs/paper-trees.md`, Section 3.7) | `run_root.sh`, lines 16 to 20; `run_part.py`, lines 56 to 57 | | that `tee` with exit code 0 wrote the same bytes to all its outputs |
| checker-2 side records byte count and sha256, equal to the `ROOT` line, 1,306 of 1,306 | | `ladder_check.py`, lines 90 to 116 | `records.log` | |
| "invalid 0" in the 1,306 records of `treechk6` means $W\le2\cdot10^9$, weights $\le2\cdot10^9$, at most 16 blocks | | lines 75, 171, 188, 209, 229 of Verifier 2's source, my reading | `records.log` | that my reading of that source is right |
| largest $W$, weight, blocks in the 1,306 streams written again | | | yes (Section 3.4) | that `wscan` reads the numbers right (it is mine; its counts of lines, entries and bytes agree with the records of `treechk6`) |
| the three forms: `treecheck2p` as `treechk6`, except at a `SYM` line | yes, 29 changed streams (Section 6.1) | yes, by the author; the structure agent's Section 3 says the same | | |
| the generator writes none of the three forms | | seven lines of `nclose.cpp`, by the author and by the structure agent | no second `W` line, no `W` line off its form, no `SYM` line, no line of an unknown kind in the 1,306 streams (Section 6.3) | |
| no entry of the 1,306 streams has a `W` line and another rule line | | | by a count of lines per stream (Section 6.3) | that a node closed by `treechk6` has a rule line (its author's reading). The direct count is the second pass |
| `treecheck` and the versions of `treecheck2` accept the same false bounds, and Lemma W holds for them | yes: 1,502 cases per binary, 618 of them inside the range (Section 7.2) | the same statements in the five sources (Section 7.3) | | as for Lemma W |
| the runs of C10 and of C11, (T19), by `treecheck` read their files | | | the stored outputs: `files 1`; `files 128`, 128 expected roots matched; `files 15`, 15 expected roots matched (Section 8.1) | |
| largest $W$, weight, blocks in the files of C10 | | | yes (Section 8.3) | |
| largest $W$, weight, blocks in the 147 streams of C11, and their second reading by `treechk6` | yes (Sections 8.3, 8.4) | | | that the root lines of my packages are the nodes of the theorems (claim C9) |
| largest $W$, weight, blocks in the 15 files of the pair class nodes and $N_3$, and their second reading by `treechk6` | yes (Sections 8.3, 8.4) | | | that the 14 node lines of my package are the nodes of the theorem on the pair classes (claim C9) |
| Verifier 2's checkers have records with the byte count and sha256 of my tables for the 104 E roots, the 38 D children, UV class 0 and the pair classes 3 and 4; none for the files of C10 | | | `v2rec/v2rec.log`, `pc_v2rec.log` | that the search of the zips found every record (the script was written today by a helper process of mine; I checked three records by hand) |
