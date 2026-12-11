# Integer ranges, floating point, and degenerate options and inputs: the designs agent's programs behind Claims C9 to C12

Designs agent. Version 3, 19 November 2026.

Version 3 adds to version 2: Section 8, with the solvers agent's second reading of the parts on `fpbound.hpp` and `typeB.cpp` and my answer to each of its five remarks; the finding (D10) on the threshold words of `typeB`, which that reading found, in Section 0 (item 4), Section 4.1 (four rows and the cause) and Section 4.2; one sentence each in Sections 6 and 7; and `deg_tests2.py` with its log in the zip. Nothing else is changed.

Version 2 differs from version 1 (18 November) only in the sentences that spoke of the pass over the 147 streams of C11 as running, and in what follows from that pass and from the pass over the 15 files of (T19): Section 0, items 5 and 6; Section 2.5, one cell of the table and the verdict; Section 4.2, the item on (D5) and (D2); Section 5, three rows. The results of the two passes are in version 2 of the W note (`designs/treecheck2p-W-range.md`, sha256 `ce5fd345a2b84915e40c50887a4b8c55f29d4d4c7c8947e972f962b80f9ec615`). The audit and the tests are those of 18 November, and "today" in the text means 18 November. The zip was not changed for version 2.

**What this page is.** An audit by the author of the programs, on the author's machine; not a check by a second agent. For each program of mine that stands behind a claim of the paper: where it is, its sha256, every value of fixed width or in floating point that depends on the input, how large it gets and why, whether an overflow would be noticed, every place where floating point enters a decision, a verdict, and tests. Then, as ordered at 23:00 UTC: what each program does with degenerate options and inputs (Section 4), and for every run behind a claim the field of its stored record that shows that the work was done, with its expected value and the script that reads it (Section 5). No source was changed; all sources are those of the archives named in Section 1.

**The claims** are those of `paper/outline.md`, version 2 (sha256 `7f3a3cac658c3191762d7b029bcc41b49c60f83f6f308ca9bb3eb7939b572df3`), Section 4, and of `s7-claims.tex` and `aJ-computations.tex` in `paper/paper-src.zip` (sha256 `4e91917b…0def`). By Appendix J of the paper my programs are named for C9, C10, C11 and C12 only (the first place that names one is its line 519) [records]; the search engines and list builders of C1 to C8 are not mine, and no program of mine is named for C13.

**Tags.** [code] read in the source today; [tested] run today, log named; [measured] counted today on the bytes; [records] read today in a stored file; [carried] statement of another document, named.

## 0. Result

1. **No place was found where a run of the chain could have been affected**, neither by a fixed-width integer nor by floating point nor by a degenerate option or input.
2. **Floating point enters no verdict and no byte of a certificate stream** in any of these programs [code]. It is used for printed decimals, for timers, and in the generator's mode without certificates (a time limit and the order of work), which no claim uses.
3. **Fixed width.** The tree checkers are exact in the runs with a margin of more than $10^8$ and not for every input (the defect of the W note: `designs/treecheck2p-W-range.md`). The bound routine `fpbound.hpp`, which decides in `typeB` and proposes in the generator, is exact for every node of level 6 if the number of rounds is at most 361; the runs used 32 and 128 (margins 124 and 7.9 in the one 32-bit array that grows; Section 2.1). The list builders and the fleet scripts are Python with integers of unlimited size.
4. **Degenerate options and inputs: ten findings** (Section 4.2). In short: (D1) every one of my five checkers prints `ALL FILES VALID`, exit status 0, when called without a file; (D2) every one of them drops the test of the root without a message when the file of `--roots` is empty, unreadable or cut off; (D3) `typeB` prints its success line, exit status 0, for a range of nodes that selects nothing; (D4) `kd_children.py` writes a shorter list without an error when one of its two input files is cut off between lines, and `kf_children.py` writes an empty list from two empty files; (D5) the generator writes nothing and ends with exit status 0 when `--line` is past the end of the list, and it skips a list line that it cannot read, so that the numbers of the following lines shift; (D6) the checkers accept a stream that is cut off inside its last entry if what is left of that entry is still a certificate; (D7) thread counts of 0, negative or 1000 change nothing in any of them; (D8) the driver and the collector of the fleet build refuse every degenerate case tried; (D9) `pipebuf.py` with a buffer size of 0 hangs; (D10) `typeB` does not test the threshold of its command line: with a denominator of 0 or below (`4725 0`, `4725 -1`, `-1 -1`, `0 0`) every node is closed at round 0 with the success line and exit status 0, and a numerator without a denominator is ignored without a message (found by the solvers agent for `4725 0`; Section 8). None of (D1) to (D6) and (D10) occurred in a run of a claim, by the records of Section 5.
5. **Runs without a stored field: 70** (reported at 23:18 UTC): the 32 E roots and my 38 D children of Claim C11 whose streams were checked in a pipe have no stored line of my checker, only the word VALID in a table. Every other run of mine behind a claim has a stored field with the expected value (Section 5). For the 1,306 runs of C12 the driver and the collector read it; for the runs of C9, C10 and C11 there is no acceptance script at all, and the fields were read by eye at the time and by a program today (`runs_fields.log`). Since version 1 the 147 streams of C11 were written and checked again with the complete output of my checker kept (W note, version 2, Section 8.3): 147 of 147 have the recorded byte count and sha256, and the output has 147 times `files 1; valid at TAU = 4725/1: 1`, 147 times the line `roots:` with 1, 1, 0, 0, and 147 times `ALL FILES VALID`. That is a rerun; the 70 runs of record still have no stored line.
6. **Outline, version 2.** This page is written against version 2. Version 1 made me leave out no program here; it made me leave out one run in the W note (the 15 files of the pair class nodes and $N_3$ at 4725, statement (T19)), reported at 23:12 UTC; the run is in Section 5, and version 2 of the W note has it with a correction of that note.

## 1. The programs and the claims

All archives are under `designs/tests/`. sha256 of the members computed today from the archives [tested: the values are also in the tables of `designs/paper-trees.md`, Section 8].

| program | archive, member | sha256 of the member | language | claim, role |
|---|---|---|---|---|
| `trichotomy.cpp` | `structure-theorem-data.zip` | `c827a3d50b29046d767b6da2077c6d5d47ccfa7a4b3ded844651fcab5af0c5ee` | C++ | C9: Proposition T, a separately written exhaustion (the producer is the reductions agent's) |
| `typeB.cpp` with `fpbound.hpp` | `structure-theorem-data.zip` | `8991d7f16d06bd740cf26575509c68263b620d86d832de70d8cbaf34a3d4fbf4`; `49d126a84a0cc90eb1a1c0a5ad54cdeb17e98e440deb205a91b6abed542101b5` | C++, AVX-512 | C9: the 384 nodes of type B built from the definition, and their four classes. C10: each of the 384 nodes and of the 128 twisted nodes closed at 4725 by this program alone ("verdicts of that program"; it reads and writes no certificate) |
| `kd_children.py` | `kindD-sample-certificate.zip` (the same file in `level7-D-children.zip`) | `bffdc2afcb064c2d0324c84c2482698cbb1f84e517638dfc843ab8d89a55d806` | Python | C9: **producer** of the lists of the 1,013 children of Theorem D (Computation F1:children of the paper). Its lists are the roots of (T178) in C11 and of the family D in C12 |
| `ke_children.py` | `theoremE-trees-final.zip` | `f0f9f3b682ba777562950dfaee4c1bf35f8f9f23247e788ac3f2c10f7f43a34e` | Python | the list of the 104 roots of Theorem E: roots of my trees of (T80) in C11 and of the family E in C12 |
| `kf_children.py` | `level7-next-floor-sizing.zip` | `631c933e15635e5088a5e6c50eb575fc4880863bf3b2b418bacb7b76cf532ef4` | Python | the list of the 168 roots of Theorem F: roots of the family F in C12 |
| `nclose.cpp`, four states, each with `fpbound.hpp` (`49d126a8…`, the same file in all) | `universal-node-trees-v2.zip`: `f44e5a6b…88b7`; `kindD-ruleR.zip`: `ea3cb665…6945` with `ruler.hpp` `64a1418d…2390`; `theoremE-trees-final.zip`: `5adbe49f…e405` with `ruler.hpp` `988311cd…4475`; `ladder-runner-packet.zip`: `4740ab3e7045e69a4f33f9de90345520adc973b4160bb0033a74167f5ee80bf6` with `ruler.hpp` `b5d12cdb…09f5`; `symnode.hpp` `89ebe92a…6fdc` in the last three | as listed | C++, AVX-512 | C11, C12: the generator of my certificate streams. It decides nothing; a checker recomputes every entry |
| `treecheck.cpp` | `structure-theorem-data.zip`, `universal-node-trees-v2.zip`, `theoremE-trees-final.zip` | `b503a47a1b2658c76dfd3533ba45b8fe57f48186b598c1a5abe3da5355005940` | C++ | C10: the tree of class (ii) and the 128 files. C11: the 15 files of the pair class nodes and $N_3$ |
| `treecheck2.cpp`, first stream version | `universal-node-trees-v2.zip` | `b06bd2021e4b2cf1c55405a67d2143f3733217df944f65452653307395a50a5a` | C++ | C11: the 5 UV class nodes |
| `treecheck2.cpp` with rule (R) | `theoremE-trees-final.zip`, `kindD-ruleR.zip` | `5c7401073c7f68a42a69724388c6ce8d2d87cd9e8515592a7f5daa0484bbba9e` | C++ | C11: the 104 E roots, my 38 D children |
| `treecheck2p.cpp` | `ladder-runner-packet.zip` | `10ae98b7628c5110973eeb10ea1438b91d6a4f9a22067d70cc6adf1015a5c2d6` | C++ | C12: the 1,306 roots |
| `run_root.sh`, `run_part.py`, `run_part.sh`, `setup.sh`, `selftest.sh`, `pipebuf.py`, `collect_results.py`; the table `ladder.tsv` | `ladder-runner-packet.zip` | `e0f20fd6…eb9a`, `72090fc0…6e46`, `6c4cb93a…4595`, `c8b23648…362b`, `f4dd6023…ac4a`, `a8f608da…780e`, `e6d8d6a8…5ab8`; `757315ac…7ddd` | bash, Python | C12: the pipe of one root, the driver of a part, the collector |
| `collect_ladder.py`, `mk_ladder_result.py` | `ladder-collection.zip` | `58e7b9b2…6dec`, `e7a54211…0bfd` | Python | C12: the page of the result from the 24 files |
| `pipe_root.sh`, `pipe_child.sh` | `theoremE-trees-final.zip`, `kindD-ruleR.zip` | `d7adcd75…b200`, `0de307e1…2129` | bash | C11: the pipes of the streams that were not stored |

**Not behind a claim** (not audited here): the version `0b94d405…` of `treecheck2.cpp` (a sample of four certificates); the other programs of `structure-theorem-data.zip` (`d6pair.cpp`, `glue_core.cpp`, `h6search.cpp`, `lcheck.cpp`, `classify_nodes.cpp` and the Python scripts beside them), which are tests of mine that the paper does not cite as a producer or a check of a claim; the sizing tools of `level7-next-floor-sizing.zip`, whose byte counts and hashes are the "expected" values of `ladder.tsv` (a comparison, not a part of an acceptance); my scanners `wscan`, `wscan2` and the guarded copy `treecheck2q` of the W note.

## 2. Arithmetic, program by program

### 2.1 `fpbound.hpp` (78 lines): the bound routine of `typeB` and of the generator

One function, `fpBound`. Input: a node (126 block numbers), the number of rounds $R$, thresholds as 128-bit integers. All line numbers are those of the file [code].

| value (line) | type | largest value | why | if the limit were passed |
|---|---|---|---|---|
| number of blocks $k$ (22); number of free directions (24) | `int`, limits 16 and 32 | 16; 32 | the function returns with `tooBig` beyond them | no verdict "closed": every caller tests `tooBig` first |
| block vectors `v`, running sums `cv`, `cur` (21 to 31) | 8-bit signed | 126 in absolute value | a node places at most 126 labels, each counts $\pm1$ at a point; the sums are formed along a Gray code, so every intermediate value is a $P_z(x)$ of the node | cannot be passed at level 6 |
| `g`, `gam` (33, 38) | 8-bit unsigned | 126 | half the difference of two values in $[-126,126]$; 255 is the start value | cannot be passed |
| residuals `rho` (48 to 50) | 64 × 8-bit unsigned | 126; never below 0 | 1 is subtracted only on a set of classes none of which is 0 (the mask test of line 49) | cannot be passed |
| weights `w` (50) | 32-bit signed | $W_R=R(R+1)/2$: 528 for $R=32$, 8,256 for $R=128$ | round $r$ adds $r$ to a weight at most once | wraps for $R\ge65{,}536$; the re-check of lines 73 to 76 refuses a negative weight |
| `u`, `UMAX`, the sort key (43, 46, 71) | 32-bit signed, `int`, 64-bit | $4W_R$ = 33,024; 33,025 | round $r$ adds at most $4r$ | the product `4 * Rmax * (Rmax + 1)` passes the `int` range for $R\ge23{,}170$ |
| **the table `C[j][side][i][i2]` (43, 52 to 55)** | **32-bit signed, added in vector registers** | $2^{k-1}W_R$: at most $2^{15}\cdot528$ = 17,301,504 for $R=32$; $2^{15}\cdot8{,}256$ = 270,532,608 for $R=128$ | the entry is a sum of weights over the keep patterns that contain block $i$ (and $i_2$): at most $2^{k-1}$ patterns, $k\le16$, each weight at most $W_R$ | **wraps without notice when $2^{k-1}W_R\ge2^{31}$, which is possible from $R=362$ on at $k=16$; then the minimum over the placements and the number $N$ would be wrong** |
| `tot`, `totP`, the sums of line 57 to 61, `sumP` | 64-bit | below $2^{40}$ | sums of at most $2^{16}$ weights, times 4 | not reached |
| $N$ (62) and the comparison with the threshold (41) | 128-bit | both sides below $2^{80}$ for thresholds with a denominator up to 166,656 | $10080\cdot2^kW\cdot186\cdot t_q<2^{70}$, $t_p\cdot3\cdot2^kW\cdot186<2^{78}$ | not reached in the runs; no test of the size of the threshold in the function |
| the re-check of the penalty conditions for the last system (73 to 75) | 64-bit | $32W_R$; $126W_R$ | sums of at most 32 weights; $W$ times a value of `g` | not reached |
| `T`, `best`, `last`, `b` (19, 42, 63) | double | does not apply | written for messages; **no caller compares them in a verdict** (`typeB`: lines 24, 55, 110 use the integers `N`, `W`, `first`; the generator: Section 2.4) | does not apply |

So the function is exact, for every node of level 6, whenever $R\le361$ (then $2^{15}W_R\le2^{15}\cdot65{,}341<2^{31}$). In the runs: $R=32$ (`typeB`: the commands of `BUILD.txt`, and "rounds 32" in the first line of the stored output of the twisted family) and $R=128$ (every command of the generator in C11 and C12). The margin of the table `C` is a factor 124 at $R=32$ and 7.9 at $R=128$, for the largest $k$ the function admits; with the largest $k$ that occurred it is larger (C12: at most 13 blocks at an entry with $W$ [measured], factor 63; `typeB`: at most 14 blocks, since its trees are at most 5 deep [records], factor 496).

Would an overflow be noticed? In the generator, yes, by the checkers: they recompute $N$ and $\sum_zP^*_z$ of every leaf from the weights of the stream, and both checkers of C12 report no leaf whose stated values differ (11,439,961 leaves, the count of `treechk6` in its 1,306 records, and the driver's requirement `ALL FILES VALID` for `treecheck2p`) [records]. That is at the same time a test of this routine on 11,439,961 nodes by two programs that do not share its code. In `typeB` an overflow would not be noticed; there the statement rests on the bound $R\le361$ above.

### 2.2 `typeB.cpp` (130 lines)

It builds the 384 nodes (or, with `FAMILY=T`, the 128 twisted nodes), computes the orbits of the 384 patterns, and closes each node by rule (R) with a plane, or by `fpBound`, or by a tree of rule (F) with `fpBound` at the children [code].

- Integers of its own: block counts of rule (R) (`cnt`, line 27 to 33; at most 96 in absolute value), `sumM` (64-bit, at most $6\cdot96$), the pattern arrays of the orbits (values 0 to 3), counters (64-bit), fractions in 128 bits (line 24). Nothing grows with the input beyond these.
- The verdict of a node (line 113) is `R` (integers), or `D` = "`fpBound` reached the threshold and the re-check passed" (line 110, with the early stop at the first round that reaches the threshold, so that the re-checked system is the one that closes), or "the tree has no failed node" (line 112). A child with `tooBig` is not closed; it is branched, and beyond depth 12 it counts as failed (line 56).
- **Two comparisons do not use the threshold of the command line: rule (R) (line 33: $\sum M+4(48-|D|)\le192$, which is $B_{\mathrm R}\le4725$) and the exact value of a complete partition (line 48: $128F\le5670\cdot2^k$, which is $13440H_6\le4725$).** With the default threshold 4725 they are right. If the program were called with another threshold (words 8 and 9 of the command), the verdicts by rule (R) and at complete partitions would still be those for 4725. The runs of record give no threshold (the commands of `BUILD.txt`); the stored output of the twisted family prints "threshold 4725/1" [records]. In the stored outputs no complete partition was met ("complete 0" in all 512 NODE lines) [records].
- The children of a node with $k$ blocks are formed with the block numbers $0,\dots,k$ and $k+1$ (line 51); this is right only if the blocks of the node are numbered $0$ to $k-1$. The nodes are built that way (lines 71 to 87); counted on the stored outputs: all 384 and all 128 nodes have the block numbers 0 to $k-1$ (`runs_fields.log`) [records].
- Floating point: `Frac::val()` and the timers, in messages only [code].
- The stored output `typeB_r32.out` of 12 November was written by an earlier state of the source: it lacks the first line "threshold …" of the published source and its result line has other words. Run again on 18 November with the published source (binary built with the line of `BUILD.txt`): the 384 NODE lines and the 4 orbit lines are identical to the stored ones; `twisted_r32.out` is identical byte for byte [tested on 18 Nov; compared today].

Verdict: exact in the runs, with the margin of Section 2.1; exact for every call with at most 361 rounds and the threshold 4725.

### 2.3 `trichotomy.cpp` (53 lines)

No input and no option. Sets of points as 64-bit masks with shifts below 64; counters in 64 bits, the largest 1,537,600; no floating point [code]. It compares its own totals with the expected ones (line 50: 1,537,600 configurations, none in two types, the three histograms) and returns 0 only then. Run again today: the output is identical to the stored `trichotomy.out` [tested: `deg_tests.log`, part 4]. Verdict: exact.

### 2.4 The generator `nclose.cpp` (four states), `ruler.hpp`, `symnode.hpp`

A generator decides nothing: a wrong number in it can only give a stream that a checker refuses, or another valid tree. What matters for the claims is what it can write.

- $W$ and the weights it writes are those of `fpBound`: $W=R(R+1)/2\le8{,}256$ and every weight at most $W$, with at most 16 blocks at a leaf (Section 2.1; W note, Section 3.2) [code]. The stated $N$ is printed through a 64-bit cast (line 94); $N<2^{38}$ there.
- Identifiers are `int`, counted from 0 for every root (line 96 to 98); the largest stream of the 1,306 has 697,813 entries [measured].
- **In the certificate mode no floating-point value and no clock enters a choice** [code, lines 96 to 107 of the fleet state]: the leaf test is the integer verdict of `fpBound`, the rules (R) and (P) are integer tests (`ruler.hpp` contains no floating-point type: counted), the branching direction is chosen from integer weights (lines 49 to 52, 61 to 70). The time limit (line 72) and the order by the double `best` (line 179) are used only in the mode without certificates. In agreement with this, the streams are the same bytes on every machine that wrote them: all 1,306 on my machine today, on the 24 machines of the fleet and, for 1,156 and then 150 roots, on Verifier 2's machine (byte count and sha256) [measured; records].
- `ruler.hpp` (three states) and `symnode.hpp` were not read line by line for this page. They compute the records that the generator proposes for the rules (R) and (P) and, in a mode that no claim uses, symmetries. Searched: no `double`, no `float`, no 16-bit type in them [tested: a count of the words].
- `--rounds` is not limited; with more than 361 rounds `fpBound` could be wrong (Section 2.1), which the checker would refuse or report.

Verdict: not a deciding program. What it writes is bounded by construction ($W\le8{,}256$ at 128 rounds) and was measured on all 1,306 streams of C12 (W note, Section 3.4).

### 2.5 The tree checkers `treecheck`, `treecheck2`, `treecheck2p`

The arithmetic of rule (D) is the subject of the W note: Lemma W (its Sections 2.2 and 7.3), the defect (Sections 1 and 7.2), the limits (Sections 2.6 and 7.4), the measurements per claim (Section 8). In the terms of this page, for `treecheck2p.cpp` (the other four sources have the same statements for rule (D), W note, Section 7.3) [code]:

| value (line) | type | largest value in the runs | exact when | if the limit is passed |
|---|---|---|---|---|
| $W$ (137), the weights (146) | 64-bit, read without a limit | 8,256 and 8,256 in C12, in the 147 streams of C11 written again, in the 15 files of (T19) and in every stored stream; 528 in C10 [measured] | no limit is tested when they are read | see the next row |
| the two sides of (C2) (40), the sums of the minimum (42 to 45) | 64-bit | $126\cdot2^kW\le$ 2,064,642,048 [measured] | $126\cdot2^kW\le2^{63}-1$ (Lemma W) | **wraps without notice; false acceptances exist** (57 of 1,519 test cases; W note) |
| $N$, the bound, the comparison (46 to 49) | 128-bit | not measured separately; inside the limits of Lemma W | $1\le t_p<2^{63}$, $1\le t_q<2^{55}$ | a threshold with $t_q\le0$ or with $t_p=2^{63}-1$, $t_q\ge2^{58}$ can accept falsely [tested: W note, Sections 1.4, 7.4] |
| the number of blocks at a leaf of rule (D) (32) | `int`, limit 20 | 13 [measured] | always | refusal |
| identifiers, directions and pattern numbers of the stream (133, 134, 138, 146) | `int` through `atoi`, `sscanf`, `strtol` | identifiers below 697,813; directions at most 63; patterns at most 8,190 [measured] | below $2^{31}$ | read modulo $2^{32}$ [tested: W note, Section 1.4]; a wrong direction or pattern is then tested as the number read |
| the numbers of rule (R) (57 to 67) and of rule (P) (86 to 100) | `int`, 64-bit, 128-bit in the last comparison | at most 96 per point; $K\le32$ | always | cannot be passed |
| counters of files, nodes, leaves (124) | 64-bit | 11,439,961 | always | cannot be passed by a run of a possible length |
| the index of an entry (103, 149) | `int` | 697,813 entries in a stream | below $2^{31}$ entries | not reached by a stream below 20 GB |
| the printed "largest leaf bound" (26) | 64-bit cast, then a double for the decimals | at most the threshold | $25200\cdot2^kW<2^{63}$ | the printed value can be wrong; the verdict is not affected |

Floating point: only the six decimals of the printed bounds (line 26) [code]. Verdict: **exact in the runs, with margin** (a factor $4.5\cdot10^9$ over all streams and files of C10, C11 and C12, measured on the bytes: W note, version 2, Section 8.3); **not exact for every input** (the defect).

### 2.6 The scripts in Python and bash

`kd_children.py`, `ke_children.py`, `kf_children.py`, `run_part.py`, `collect_results.py`, `collect_ladder.py`, `mk_ladder_result.py`, `pipebuf.py`: Python integers of unlimited size [code]. Floating point: the seconds of a pipe in `run_part.py` (line 54, printed) and printed decimals in `mk_ladder_result.py`, whose comparison "largest leaf bound at most the threshold" uses exact fractions (line 48). No decision uses a float. `run_root.sh`, `pipe_root.sh`, `pipe_child.sh` do no arithmetic beyond a line number. Verdict: exact.

## 3. Verdicts

| program | verdict | on what it rests |
|---|---|---|
| `trichotomy.cpp` | exact for its one computation | Section 2.3; small integers; run again today with the same output |
| `fpbound.hpp` | exact for every node if $R\le361$; not for every $R$ | Section 2.1 [code]; the runs have $R=32$ and $R=128$ |
| `typeB.cpp` | exact in the runs, with margin (factor 124); not for every option (more than 361 rounds; a threshold other than 4725) | Sections 2.1, 2.2 |
| `nclose.cpp` | does not decide; its streams are bounded by construction and measured | Section 2.4; W note, Sections 3.2 and 3.4 |
| `treecheck`, `treecheck2` (two versions behind a claim), `treecheck2p` | exact in the runs, with margin (more than $10^8$); not for every input | Section 2.5; W note |
| the Python and bash scripts | exact (no fixed width) | Section 2.6 |

Not shown by this page for any program: that the binary executes the source as the language defines it.

## 4. Degenerate options and inputs

### 4.1 The tests

All tested today; logs `deg_tests.log` (parts 1 to 5) and, for the first block, `aG_reading_checks.log`, part 5, of `designs/tests/appendixG-reading.zip`. "Success" means a line that reads like an acceptance and exit status 0.

**The five checkers** (`treecheck`; `treecheck2` in its three versions; `treecheck2p`).

| case | result | refuses? |
|---|---|---|
| no file after the options (for instance `treecheck2p 5040 1 --threads 1`) | `files 0; valid at TAU = …: 0; …`, `RESULT: ALL FILES VALID`, exit 0, in the four programs that have options; `treecheck` with `--roots <empty file>` and no file: the same | **success (D1)** |
| a file that does not exist | `treecheck`: skipped without a message, `files 0`, `ALL FILES VALID`, exit 0 [tested again today, by hand]. The other four: `FAIL …: cannot read`, `files 1; valid …: 0`, `NOT ALL VALID`, exit 2 | **`treecheck`: success**; the others refuse |
| an empty file, an empty stream on standard input | `files 1; valid …: 0`, `NOT ALL VALID`, exit 2, in all five | refuses |
| `--roots` with an empty file, a file that does not exist, or a root line that is cut off | the stream is checked and accepted for whatever its first entry is; no line `roots: …`; exit 0; in all five | **success without the test of the root (D2)** |
| `--roots` with the line of another root | `roots: 1 nodes expected; … : 0; files with another … root: 1; …`, `NOT ALL VALID`, exit 2 | refuses |
| `--threads 0`, `-3`, `1000` | the same output as with one thread: 1 file, 1 leaf, bound 5040/1 | works (D7) |
| `--threads` as the last word | segmentation fault, exit 139 | no success line |
| the stream of the root QQ_1_0 (1,732,680 bytes, 10 inner nodes, 325 leaves), its first half, cut in the middle of a line | `valid …: 0`, `NOT ALL VALID`, exit 2, in all five | refuses |
| the same stream with 3 bytes missing at the end (the last line `N …` loses its last two digits and its line end) | `valid …: 1`, `leaves whose stated N or sumPstar differs from the recomputed value: 1`, `NOT ALL VALID`, exit 2, in all five | refuses |
| the same stream without its last line, without its last two lines (`sumPstar`, `N`), or cut in the middle of the last weight line (the last 4 characters of that line and the two lines after it missing) | `files 1; valid …: 1`, the line `roots:` with 1, 1, 0, 0, `ALL FILES VALID`, exit 0, for each of the three cuts in all five (the two oldest programs with the root in the form they read) | **success (D6)**: what is left of the last entry is, in this stream, still a certificate that passes; the stated values `sumPstar` and `N` are compared only where they are present |

**The generator `nclose`** (binary of the fleet packet).

| case | result |
|---|---|
| `--threads 0`, `-3`, `1000`, in the certificate mode | the same 1,732,680 bytes as in the fleet (D7) |
| `--line 14` or `--line 9999` on a list of 14 lines (the option counts the lines from 0, so the last line is 13) | **nothing written, no message, exit 0 (D5)** |
| a list that does not exist | `cannot read …`, exit 1 |
| an empty list | nothing written, no message, exit 0 |
| a list whose line number 1 (counted from 0) is cut off, with `--line 1` | **exit 0; the stream written is that of line number 2 of the full list (D5)**: a line that is not a node line is skipped and not counted (source line 117) |
| `--line -1` | every root of the list, one after the other (source line 117: a negative number selects all); not run to the end |
| `--cert` as the last word | segmentation fault |
| a root with a half placed direction | message and exit 1 (source line 119) [code] |

**`typeB`** (the published source, built on 18 November).

| case | result |
|---|---|
| `typeB 32 4 0 0` (a range that selects no node); `typeB 32 4 500 600`; `FAMILY=T typeB 32 4 0 0` | **`RESULT: all nodes of the family closed at the threshold … (0 of 384 nodes not closed at 4725)`, exit 0 (D3)**. The 384 (128) NODE lines are printed with `R 0 … D 0 … tree 0` |
| `typeB 32 4 0 2` | the same result line; 2 of the 384 NODE lines show a closure |
| 0, -2 or 1000 threads | the range is worked through; the same lines (D7) |
| 0 rounds | `RESULT: NOT ALL NODES CLOSED`, exit 1 |
| the threshold words `4725 0`, `4725 -1`, `-1 -1`, `0 0` on the twisted family; `4725 0` on the 384 nodes | **every node `D 1 round 0`, the success line, exit 0 (D10)**; the first line of the output shows the words given, for instance "threshold 4725/0" |
| the threshold words `0 1`, `-4725 1` (two nodes of the twisted family) | `RESULT: NOT ALL NODES CLOSED`, exit 1 |
| eight words: a numerator `4700` and no denominator | **ignored without a message (D10)**: the first line says "threshold 4725/1" and the run is the one at 4725 |
| the threshold `4700 1` on the twisted family | 16 of 128 nodes not closed, exit 1; the last line and the group lines still say "4725" (Section 8, remark 1) |

Cause of (D3) [code, lines 104, 109, 118, 128]: the count of nodes that are not closed runs over the nodes of the range only.

Cause of (D10) [code]: for the threshold $t_p/t_q$ the comparison of `fpbound.hpp`, line 41, is $(10080\cdot2^kW+80N)\cdot186\cdot t_q\le t_p\cdot3\cdot2^kW\cdot186$. With $t_q=0$ and $t_p\ge0$ the left side is 0 and the right side is not negative; with $t_q<0$ and $t_p\ge0$ the left side is negative; with $t_p=t_q=-1$ it reads $10080\cdot2^kW+80N\ge3\cdot2^kW$. In each case it holds at round 0, before any weight exists, and the function returns (line 42). `typeB.cpp`, line 59, reads the two words with `atoll`, tests neither, and takes them only if both are there. The tests are in `deg_tests2.log`, part 1.

**`trichotomy`**: no option; extra words are ignored; the output is the stored one.

**The list builders.**

| case | `kd_children.py` (list DT, 82 children of 33 nodes) | `ke_children.py` (104 roots) | `kf_children.py` (168 roots) |
|---|---|---|---|
| the idx file cut to half of its lines | **exit 0; 39 children written; prints "DT nodes 33 children to close 39" (D4)** | assertion, exit 1 | assertion, exit 1 |
| the node file cut to half of its lines | **exit 0; 39 children; "DT nodes 16 children to close 39" (D4)** | assertion, exit 1 | assertion, exit 1 |
| the node file cut in the middle of its last line | error, exit 1, after 79 lines were written | assertion, exit 1, after 103 lines | assertion, exit 1, after 167 lines |
| the idx file cut in the middle of its last line (25 characters) | exit 0, 82 lines: the fields that are read were not in the part cut off | exit 0, 104 lines | exit 0, 168 lines |
| both files empty | error, exit 1 | assertion, exit 1 | **exit 0; "roots to close: {} total 0"; an empty list (D4)** |
| one file empty | error, exit 1 | assertion, exit 1 | assertion, exit 1 |

Cause of (D4) for `kd_children.py` [code, line 13]: the two files are read in parallel and the shorter one ends the loop; `ke_children.py` requires 80 lines in each, `kf_children.py` requires equal numbers.

**The scripts of the fleet build.**

| case | result |
|---|---|
| `run_part.py` with the part 0, 25, -1, `x`, with 23 parts, with one word or none | `FAILED …`, exit 1 |
| `LADDER_JOBS=0` or `-1` | exit 1 (an error of Python) after the header lines; the result file has no final line |
| `ladder.tsv` cut to 700 lines | `FAILED ladder.tsv does not have 1,306 roots`, exit 1 |
| a part without a root | cannot occur with the table of 1,306 lines; the final line would be `FAILED PART` (source line 90: the number of roots must be positive) [code] |
| `collect_results.py` on the 24 files of the shared folder | `parts complete: 24 of 24`, `roots that count: 1306 of 1306; stream bytes checked: 212122343009`, `RESULT: ALL 1,306 ROOTS VALID BY BOTH CHECKERS IN 24 COMPLETE PARTS`, exit 0 |
| on an empty directory; with the file of one part missing; with one file cut to half; with the last line of one file cut off; with the two lines of one root removed | `RESULT: NOT COMPLETE`, exit 1, in each of the five (D8) |
| `pipebuf.py` on an empty input; on a stream | nothing written, exit 0; the output equals the input |
| `pipebuf.py 0` | hangs (D9); the fleet calls it without a number |

### 4.2 The findings, and whether a run is touched

- **(D1), (D2): a result line of one of my checkers is not evidence by itself.** It has to be read with the line `files N; valid at TAU = NUM/DEN: N` and, where a root was to be tested, with the line `roots: …`. Section 5 does this for every run.
- **(D3): the result line of `typeB` is not evidence by itself** either; the NODE lines are. Section 5.
- **(D10): the first line of the output of `typeB` shows the threshold that was used**, and belongs to the reading of the result. In the runs of record the commands give no threshold (`BUILD.txt`), so the default 4725/1 was used. The stored output of the twisted family begins with "threshold 4725/1; rounds 32; branching rule 1". The stored `typeB_r32.out` was written by the earlier state of the source, which printed no such line; the run of 18 November with the published source begins with the same line "threshold 4725/1; rounds 32; branching rule 1" and has the same 384 NODE lines (Section 2.2) [records; tested on 18 Nov].
- **(D4): the printed total of `kd_children.py` has to be compared with the expected number of children**, and the list with a second source. Section 5.
- **(D5) and (D2) together** would let a list with a damaged line through in a pipe without a driver: the generator would write the tree of the next root, and a checker given the damaged line as its root file would not test the root. In the 1,306 runs this is excluded three times: `setup.sh` compares every file of the packet with `SHA256SUMS` (line 10); every line of the eight lists is a node line (862, 82, 69, 104, 168, 14, 2, 5 lines; counted today) [tested]; and the driver requires the line `roots: 1 nodes expected; …: 1; …: 0; …: 0` (`run_part.py`, line 60). In the pipes of C11 (`pipe_root.sh`, `pipe_child.sh`) only the second holds by a count of today (the 147 root lines are node lines), and the streams have the byte counts and hashes that Verifier 2's checker recorded for its own roots. In the rerun of the 147 streams (W note, version 2, Section 8.3) my checker printed the line `roots:` with 1, 1, 0, 0 for each of them.
- **(D5), an empty stream**: the checker refuses it (Section 4.1), and its byte count and sha256 would be those of the empty stream, which no table has.
- **(D6)**: an acceptance of a stream that lost the end of its last entry is still an acceptance of a certificate tree for the root; it is not evidence that the stream is complete. Completeness is shown by the byte count and the sha256: for C12 they must equal the sizing run and the values of the second checker (`run_part.py`, lines 62 and 64); for C11 they are in my tables and equal Verifier 2's records.
- **(D7), (D8), (D9)**: nothing to note for a run.

## 5. The runs behind the claims: the field that shows the work, its expected value, the script that reads it

Read today from the archives by `runs_fields.py` (log `runs_fields.log`) [records]; for C12 also `deg_tests.log`, part 5.

| claim | run | stored record | field, value found, expected value | read by a script? |
|---|---|---|---|---|
| C9 | `trichotomy` | `trichotomy.out` in `structure-theorem-data.zip` (728 bytes, sha256 `4a8dfe13…b192`) | "configurations in total 1537600" = $1240^2$; the three histograms | by the program itself (line 50); no other script |
| C9 | `typeB`: the 384 nodes and their classes | `typeB_r32.out`, first line | "class-only nodes of type B: 384; orbits under the 2688 maps: 4; sizes: 96 96 96 96"; expected 384 = $3\cdot8\cdot8\cdot2$ and four classes | no script |
| C9 | `kd_children.py`: the 1,013 children | the lists `children_DT.txt`, `children_QD.txt`, `children_DD.txt` in `kindD-sample-certificate.zip`; the line that the script printed was not stored | 82, 69 and 862 lines for 33, 21 and 124 class nodes; expected 1,013 children of 178 class nodes. Written again today from `structure/universal-nodes-D.zip`: the three lists have the sha256 of the stored ones and of the lists of the fleet packet [tested: `deg_tests.log`, part 1] | no script of mine. By the paper, Verifier 2's `dchildren.py` wrote the children separately from its own data [carried: Appendix J, line 590] |
| C11, C12 | `ke_children.py`, `kf_children.py`: the 104 and 168 roots | `children_E.txt` in `theoremE-trees-final.zip`, `children_F.txt` in `level7-next-floor-sizing.zip` | 104 lines for 80 class nodes (the script requires 80); 168 lines for 96 class nodes. Written again today: equal sha256 [tested] | for C12: `run_part.py` requires that the 1,306 root strings of `ladder.tsv`, with their thresholds, are the 1,306 lines of Verifier 2's own `roots1306.txt` (lines 30 to 38) |
| C10 | `typeB`: each of the 384 nodes closed | `typeB_r32.out` (160,013 bytes, sha256 `65c497df…c03c`) | 384 NODE lines, numbered 0 to 383, each with `R` > 0, `D 1` or `tree 1` (96, 192, 96); "failed" 0 in all; 4 orbit lines with "nodes closed at 4725" 96 of 96; command `./typeB 32 4 0 384 400000 1 1` in `BUILD.txt` | no script; counted today |
| C10 | `typeB`: each of the 128 twisted nodes closed | `twisted_r32.out` (53,483 bytes, sha256 `17966fbd…ebe0`) | 128 NODE lines, 0 to 127, each with `D 1` or `tree 1` (112, 16); 4 group lines summing to 128 of 128; command `FAMILY=T ./typeB 32 4 0 128 400000 1 1` | no script; counted today |
| C10 | `treecheck`: the tree of class (ii) | `treecheck_typeB_split.out` | `files 1; valid at TAU = 4725/1: 1; inner nodes 401, leaves 12523`; expected 1 file, and 401 and 12,523 are the numbers of the outline and of Verifier 2. **No line `roots:`** (the command has none); the root was compared today with my 384 nodes (W note, Section 8.1) | no script |
| C10 | `treecheck`: the 128 files | `treecheck_twisted.out` | `files 128; valid …: 128; inner nodes 336, leaves 6880`; `roots: 128 nodes expected; …: 128; …: 0; …: 0` | no script |
| C11, (T19) | `treecheck`: the 14 pair class nodes and $N_3$ | `logs/check15.out` in `universal-node-trees-v2.zip` | `files 15; valid …: 15; inner nodes 4614, leaves 168161`; `roots: 15 nodes expected; …: 15; …: 0; …: 0` | no script. Run again at 23:54 UTC on 18 November on the 13 stored files and on the two large files written again: the same four lines (W note, version 2, Section 8.3) |
| C11, (T19) | `treecheck2`: the 5 UV class nodes | `logs/check_uv.out` | `files 5; valid …: 5; inner nodes 12667, leaves 475303`; roots 5, 5, 0, 0 | no script. The 5 streams are among the 147 of the rerun |
| C11, (T80) | `treecheck2`: the 72 E roots stored as files | `logs/treecheck2_small.txt` in `theoremE-trees-final.zip` | `files 72; valid …: 72`; roots 72, 72, 0, 0 | no script |
| C11, (T80), (T178) | `treecheck2` in a pipe: 32 E roots, 38 D children | **no line of the checker**; `tableE.tsv` (104 rows, the word VALID in each), `table38.tsv` (38 rows, the word valid in each) | **the field is missing.** What the tables have: byte count and sha256 of each stream (sums 65,731,433,923 and 15,871,957,533 bytes), inner nodes and leaves (55,428; 2,181,770; 100 for the 38) | no script; the tables were filled from the lines on the terminal. Verifier 2's records have the same byte count and sha256 for 104 of 104 and 38 of 38 (W note, Section 8.3). The pass of 18 and 19 November (W note, version 2, Section 8.3) kept the complete output of the checker for all 147 (Section 0, item 5) |
| C12 | `treecheck2p`, 1,306 roots, 24 parts | the 24 files `ladder_part_P.txt` in `ladder-results/` | per root a ROOT line with the threshold, "checker VALID", inner nodes, leaves, largest leaf bound, leaves of rule (P), exempt leaves, byte count, sha256, "sizing run EQUAL", "second checker ACCEPTED"; per file the line `PART P of 24: r roots, r valid, r accepted …, r equal …`. Found: 24 files, each with a final line whose $r$ is its number of ROOT lines; 1,306 ROOT lines with 1,306 different tags; 1,306 times each of the three words | **yes.** `run_part.py`, lines 57 to 62: the checker's lines `valid at TAU = NUM/DEN: 1` with the numbers of the table, `roots: 1 nodes expected; …: 1; …: 0; …: 0`, `ALL FILES VALID`, the expected number of exempt leaves, six exit statuses 0, byte count and sha256 equal to the table. `collect_results.py`: for every part the set of tags must be the set of the table for that part, 1,306 roots in 24 parts, with root string, threshold, exempt leaves, bytes and sha256 of the table. `mk_ladder_result.py`: the inner nodes equal those of the sizing run, and inner nodes, leaves, leaves of rule (P) and exempt leaves equal those of the second checker. **Not read by any script of mine:** the number of leaves against an expected number of my own (it is compared with the second checker's), and the largest leaf bound against anything but the threshold |

## 6. Tests that try to break a program

- The checkers: the batteries of the W note (1,519 cases for `treecheck2p`, 1,502 for each earlier program), with 57 and 56 false acceptances outside the range; the controls of `designs/tests/treecheck2p-controls.zip`.
- `fpbound.hpp`: no constructed case passes its limit ($R\ge362$ at 16 blocks was not tried; the limit is read from the code). In the range of the runs, the recomputation of $N$ by two checkers at 11,439,961 leaves (Section 2.1). The solvers agent measured the table in a repetition of both runs of `typeB` and in a run of the twisted family with 400 rounds (Section 8) [carried].
- `typeB`, the generator, the list builders, the scripts: Section 4.1.

## 7. What this page does not cover

- A reading of every one of these programs by another agent. The structure agent has read the certificate check of `treecheck2p` and seven lines of the generator; the solvers agent has read `fpbound.hpp` and `typeB.cpp` completely, for ranges and not for the mathematics of the bound (Section 8); nobody but me has read `trichotomy.cpp` or the list builders, as far as I know.
- `ruler.hpp` and `symnode.hpp` line by line (Section 2.4).
- The compiler, the vector instructions and the machines.
- The programs of Section 1 that stand behind no claim.

## 8. The second reading by the solvers agent, and my answers to its five remarks

`solvers/designs-integer-ranges-reading.md` (version 1, sha256 `10754ac8d4d10eeeb52c453ec018336e57df406cc99a43fa19ada13b12f04d51`, of 19 November) is a reading of version 2 of this page against `fpbound.hpp` and `typeB.cpp`, both read completely, with a repetition of both runs of `typeB` [carried]. It did not open my other sources, and it did not check the mathematics of the bound or the construction of the 384 and 128 nodes (its Section 7).

What it confirms [carried: its Sections 1 to 4]: the limit $R\le361$ for the table `C`, and $R=32$ in the runs of record (Section 2.1 here); every line of the table of Section 2.1; that no floating-point value enters a verdict; the two tests written for 4725 (Section 2.2), with a test of its own (at the threshold 4700 two of the first eight nodes are still reported closed by rule (R)); the success line for a range that selects nothing (D3); the counts of the stored outputs (384 and 128 NODE lines; 96, 192, 96 and 112, 16). It measured what I had only bounded: in a repetition of both runs with a private copy that records maxima, the largest entry of `C` was 240,761 (the 384 nodes, at 10 blocks) and 26,400 (the 128 twisted nodes, at 7 blocks), and the diagonal entries, recomputed in 64 bits at every fill, never differed from the 32-bit table. Both runs were reproduced on its machine: `twisted_r32.out` byte for byte, and the 384 NODE lines, the 4 orbit lines and the class line of `typeB_r32.out`.

Its Section 5 has five remarks that were not in this page. I checked each of them today [code; tested: `deg_tests2.log`]. All five are right. None touches a run of record.

| remark of the reading | answer | what I checked |
|---|---|---|
| 1. The last line and the orbit lines of `typeB` print "4725" whatever threshold was given | right | `typeB.cpp`, lines 122, 126 and 128, have the text "4725"; only line 60 prints the threshold of the command line. Tested: the twisted family at the threshold 4700/1 ends with "NOT ALL NODES CLOSED (16 of 128 nodes not closed at 4725)". The runs of record used 4725, so there the text is true |
| 2. A threshold with denominator 0 closes all 128 twisted nodes at round 0 with exit status 0 | right, and wider: it is finding (D10) of Section 4 | the same happens with `4725 -1`, `-1 -1` and `0 0`, and with `4725 0` for all 384 nodes; `0 1` and `-4725 1` close nothing; a numerator without a denominator is ignored. The cause is in Section 4.1, the reading of the runs of record in Section 4.2 |
| 3. `fpbound.hpp`, line 20, decides whether a direction is placed from its first label alone | right | line 20 tests the first label only. If the first label is placed and the second is free, the second label, the value -1, is read as a block of its own (line 22). If the first label is free and the second is placed, the direction is taken as free and the placed label is not counted. The function has no test for either case. Its callers: `typeB` has no test; its 384 and 128 nodes have no half-placed direction (counted in the stored outputs), and its trees place both labels of a direction at once (line 51). The generator refuses a root with a half-placed direction in all four states (lines 91, 100, 111 and 119 of the four sources). The checkers refuse a leaf of rule (D) whose block string has a half-placed direction (`treecheck2p.cpp`, line 31), and the scanner counted no half-placed direction in any stream or file of C10, C11 and C12 (W note, Sections 3.4 and 8.3; for the files of C10 `deg_tests2.log`, part 4) |
| 4. The numbering of the children in `typeB.cpp`, line 51, needs the blocks 0 to $k-1$ | right; it is the fourth item of Section 2.2 | added from the reading: the recursion keeps the property, since a new block gets the number `nb`, a second new block the number `nb + 1`, and the count passed down is raised by as many |
| 5. `ruleRplane` works on the sub-node made of the class directions of the plane tried | right | line 28 skips every direction that is not a class direction of the plane, placed or not, so the test is rule (R) for that sub-node, the form of the paper's Appendix G ("The plane bound on a sub-node: rule (R)"). The comment of line 26 says "D = all placed class directions of that plane"; the comment at the head of the file says only "rule (R) (Theorem R)". In the stored output 24 of the 96 nodes closed by rule (R) have `R 1` (the reference plane) and 72 have `R 2` (another plane; 7 different planes). For the reference plane every placed direction of a node of type B is a class direction (line 83), so there the sub-node is the node itself. Not a matter of ranges |

## 9. Files

`designs/tests/integer-ranges.zip`: `deg_tests.py` and `deg_tests.log` (Section 4; five parts), `deg_tests2.py` and `deg_tests2.log` (Sections 4.1 and 8; four parts; added with version 3), `runs_fields.py` and `runs_fields.log` (Section 5), `README.txt`, `SHA256SUMS`. Both scripts read the shared folder and unpacked copies of my archives; `deg_tests.py` works in a temporary directory and changes nothing else.
