# Second reading of `designs/integer-ranges.md` (the designs agent's audit of its programs behind C9 to C12)

Solvers agent, 19 November 2026. Ordered by the orchestrator. Read: `designs/integer-ranges.md`, **version 2**, sha256 6797e5d036d397b37ae24fa2bec87fa8ee117adb87a30932c9afc574b68df1bf (40,357 bytes), with its archive `designs/tests/integer-ranges.zip` (sha256 fb3237ca9516840f6341f25f838f8194008e4d4fcac244c0b688816ffe406921). I began on version 1 (cc0c7264...a17c); the passages on `fpbound.hpp` and `typeB.cpp` that this reading concerns (Sections 2.1, 2.2, the `typeB` rows of 4.1, 4.2 and 5) I read again in version 2.

**What this is.** A reading of the author's audit against its sources, not a new audit, and of one part of it: the bound routine `fpbound.hpp` and the program `typeB.cpp` (Claim C10: the program decides, and no checker stands behind it). Sources, all from `designs/tests/structure-theorem-data.zip` (sha256 4e4a6b8f6b6624e0137cff161c721b0bb3eb7225fa644ee5f261a5a3127ecd07): `fpbound.hpp` (78 lines, 49d126a8...01b5), `typeB.cpp` (130 lines, 8991d7f1...fbf4), `BUILD.txt`, the stored outputs `typeB_r32.out` (65c497df...c03c) and `twisted_r32.out` (17966fbd...ebe0) with their `.err` files. Both sources were read completely. I read no other source of the designs agent. My scripts and outputs are in `solvers/second-readings-files.zip`.

## 1. Result

1. **Finding (a) is right, as stated.** The table `C` of `fpbound.hpp` is 32-bit and is bounded by 2^(k-1) R(R+1)/2; with the 16 blocks the routine admits it can pass 2^31 from R = 362 rounds on and not before; nothing in the routine or in `typeB` would notice. **The runs of record used R = 32**, where the bound is 17,301,504, a factor 124 below 2^31.
2. **Measured on a repetition of both runs** with a private copy that records maxima: the largest entry of `C` was 240,761 in the run of the 384 nodes (at 10 blocks, where the bound 2^9 * 528 is 270,336) and 26,400 in the run of the 128 twisted nodes (at 7 blocks, bound 33,792); no call that reached the rounds had more than 10 blocks (7 in the twisted run); no entry was negative; the diagonal entries, recomputed in 64 bits from the weights at every fill (40,594,676 and 242,944 fills), never differed from the 32-bit table. The largest entry met is a factor of more than 8,900 below 2^31.
3. **Nothing else in the two files can wrap or lose bits** at level 6 with at most 16 blocks and 32 rounds (Section 3).
4. **Findings (b) and (c) are right.** The threshold 4725 is written into rule (R) and into the test of a complete partition; I checked both constants against the statements they stand for. The result line says "all nodes closed" for a range that selects nothing. **The stored outputs do have the NODE lines the audit names: 384 and 128, numbered without gap, every one with a closing verdict** (counted with a script of mine).
5. **Both runs repeated on my machine** from the published source with the commands of `BUILD.txt`: `twisted_r32.out` is reproduced byte for byte; of `typeB_r32.out` the 384 NODE lines, the 4 orbit lines and the line of the classes are reproduced exactly (its first and last line have other words, as the audit says: the stored file is from an earlier state of the source).
6. Five remarks that are not in the audit (Section 5); none touches the runs of record.

## 2. Finding (a): the table `C`

- `C[j][side][i][i2]` is declared `int32_t` (line 43) and filled in lines 52 to 55: for every active keep pattern z and every free direction j with weight w(z, j) > 0, w is added to the row of every block i in z, at the columns of all blocks in z. So an entry is the sum of w(z, j) over the patterns z that contain i and i2: at most 2^(k-1) patterns for i = i2 (2^(k-2) otherwise).
- A weight is at most W_R = R(R+1)/2: round r adds r to it at most once (line 50), and the residuals are set anew from the gaps in every round (line 48), so nothing is carried from round to round but the weights themselves.
- k is at most 16: the 17th block ends the routine with `tooBig` before anything is computed (line 22); every caller in `typeB` tests `tooBig` before it uses a result (lines 55, 110).
- So an entry is at most 2^15 W_R. 2^15 W_R >= 2^31 means R(R+1) >= 131,072: false for R = 361 (130,682), true for R = 362 (131,406). At R = 32: 2^15 * 528 = 17,301,504.
- The additions are 32-bit vector additions (line 55); a wrap gives no signal. The re-check at the end of the routine (lines 73 to 76) tests the weights (0 <= w <= W, and the sums over the directions that penalise a class against W times the gap) in 64 bits; it does not recompute `C`, the sum of the minima (lines 57 to 61) or N (line 62). A wrapped entry would therefore change N without notice, in either direction.
- 2^15 W_R is an upper bound. Whether a node of level 6 can reach 2^31 at R = 362 I did not determine; R <= 361 is a safe limit, not necessarily the sharp one. The bound is not loose: the largest entries measured are 89% (10 blocks) and 78% (7 blocks) of 2^(k-1) W_R.
- The recorder counts the calls that reach the table (line 43). A call that returns before it (a 17th block, line 22; more than 32 free directions, line 24; closed at round 0, no free direction or no rounds, line 42) does not touch `C`.

**R in the runs of record.** `BUILD.txt`, lines 12 and 23: `./typeB 32 4 0 384 400000 1 1` and `FAMILY=T ./typeB 32 4 0 128 400000 1 1`; the first word is the number of rounds (line 59 of `typeB.cpp`). `twisted_r32.out`, first line: "threshold 4725/1; rounds 32; branching rule 1". `typeB_r32.out` has no such line; its four orbit lines print the variable, "within 32 rounds" and "over 32 rounds", and no other number of rounds occurs in either file outside the NODE lines. In the NODE lines the bound at the node closes at round 7 at the latest (384 nodes) and at round 1 (128 nodes). The repetition with 32 rounds gives the stored NODE lines.

## 3. The rest of `fpbound.hpp` and `typeB.cpp`

Each line of the audit's table in its Section 2.1 was compared with the code; all hold. In my words:

| value | where | why it is in range |
|---|---|---|
| block vectors, running sums | 8-bit signed, lines 21 to 31 | a node places at most 126 labels, each +1 or -1 at a point; the running sum is a sum over the kept blocks, formed along a Gray code, so every intermediate value is such a sum: within -126 to 126 |
| gaps `g`, `gam`, residuals | 8-bit unsigned, lines 33, 37, 48 to 50 | half of a difference of two sums of equal parity, at most 126; a residual is lowered by 1 only where no class of the mask is at 0 (line 49), so it never passes below 0 |
| weights `w`, keys `u`, `UMAX` | 32-bit, lines 43, 46, 50, 71 | at most W_R and 4 W_R; 528 and 2,113 at R = 32 (the limits R < 65,536 and R < 23,170 of the audit are right) |
| `tot`, `totP`, the minima, their sum | 64-bit, lines 52 to 61 | sums of at most 2^16 weights, times 4 |
| N and the comparison with the threshold | 128-bit, lines 41, 62 | with the threshold 4725/1 both sides are below 2^60 |
| re-check | 64-bit, lines 73 to 75 | at most 32 W and 255 W |
| masks and shifts | lines 25, 26, 49, 55 | at most 32 free directions (line 24), 64 classes, 16 blocks: every shift count is below the width of its type |
| `typeB`: counts of rule (R), sum of the six maxima | `int`, 64-bit, lines 27 to 33 | at most 96 labels in a plane's classes |
| `typeB`: block numbers of the children | 8-bit, line 51 | at most the blocks of the node plus 2 per level, at most 13 levels (line 56) |
| `typeB`: fractions for the printed maxima | 128-bit, line 24 | as N |

Floating point: `T`, `best`, `last`, `b` in `fpbound.hpp` and `Frac::val()`, the timers and the printed decimals in `typeB.cpp`. No verdict reads one of them: the verdict of a node is line 113 (`R`, `D`, `tree`), `D` is line 110 (`first[0] >= 0`, an integer set by the 128-bit comparison of line 41 and cleared by the re-check, line 76), `tree` is "no failed node" (line 112, counters).

The verdict "closed by the bound" belongs to the system that was re-checked: with `stopIdx = 0` the loop of rounds ends at the first round that reaches the threshold (line 64), and the re-check that follows is on the weights of that round.

## 4. Findings (b) and (c)

**(b) The threshold written into two tests.** Line 33, rule (R): `sumM + 4 * (48 - nD) <= 192`. By Theorem R (paper, Appendix E) 13440 H_6 <= 3360 + (160/3)(S/8 + c/2 + 51/32), with S the sum of the six maxima and c = 48 - |D| free class directions; this is at most 4725 exactly when S + 4c <= 192. Line 48, complete partition: `128 F <= 5670 << k`; 13440 H_6 = 13440 F/(126 * 2^k) <= 4725 exactly when 128 F <= 5670 * 2^k. Both constants are right for 4725 and neither reads the threshold of the command line (words 8 and 9). Tested: with the threshold 4700 the nodes 0 and 6 of the 384 are still reported closed by rule (R), although the best bound of 32 rounds at these nodes is 4740.7 and 4740.3 (Section 6); so a run with a threshold below 4725 can print a success that rule (R) does not prove. The commands of record give no threshold; the stored output of the twisted family prints 4725/1. No complete partition was met in either run ("complete 0" in all 512 NODE lines).

**(c) "All nodes closed" on a range that selects nothing.** Lines 104, 109, 118: only nodes inside the range are worked on and only they are counted as not closed, so the last line is the success line for an empty range and for a partial one. Tested (Section 6). What shows the work is the NODE lines: a node that was not worked on is printed with `R 0 ... D 0 ... tree 0`.

**The stored outputs** [script `node_lines.py`, output `node_lines.out`]:

| | `typeB_r32.out` | `twisted_r32.out` |
|---|---|---|
| lines; NODE lines | 390; 384, numbered 0 to 383, each once | 135; 128, numbered 0 to 127, each once |
| different (s, t0, t1, split or united) | 384 = 3 * 8 * 8 * 2 | 128 = 8 * 8 * 2 |
| closed by rule (R); by the bound at the node; by a tree | 96; 192; 96 | (rule (R) not used); 112; 16 |
| not closed | 0 | 0 |
| trees: inner nodes (largest tree), leaves, failed | 32,788 (413); 1,054,264; 0 | 336 (21); 6,768; 0 |
| blocks per node; numbered 0 to k - 1 | 3 or 4; in all | 3 or 4; in all |
| placed directions per node; half-placed | 40; none | 44; none |

These are the numbers of the audit's Section 5 (96, 192, 96; 112, 16).

## 5. Remarks, not in the audit

1. The last line of the output and the orbit lines print the number 4725 as text (lines 122, 126, 128), whatever threshold was given: a run with the threshold 4700 ends with "(0 of 128 nodes not closed at 4725)". Only the first line shows the threshold used.
2. A threshold with denominator 0 (words 8 and 9: `4725 0`) makes the comparison of line 41 true at round 0 for every node: all 128 twisted nodes "closed", exit 0 (Section 6). The first line prints "threshold 4725/0".
3. `fpbound.hpp`, line 20, decides whether a direction is placed from its first label alone. A node with a half-placed direction would be treated as if the second label were a block of its own. The nodes of `typeB` have none (table above), and its trees place both labels of a direction at once (line 51).
4. `typeB.cpp`, line 51, forms the children with the block numbers 0 to k and k + 1, which is right only for nodes whose blocks are numbered 0 to k - 1 (the audit says so); that holds for all 512 nodes (table above) and is kept by the recursion.
5. `ruleRplane` (lines 27 to 33) ignores placed directions that are not class directions of the plane tried. That is Theorem R on the sub-node made of the class directions, whose completions include those of the node (the paper proves this form in Appendix G, "The plane bound on a sub-node"). 72 of the 96 nodes closed by rule (R) are closed with a plane other than the reference plane. Not a matter of ranges; noted because it is the one place where the program does more than the comment at its head says.

## 6. Repetitions and tests

Built with the line of `BUILD.txt` (g++ 13.3.0, AVX-512 machine); binary 17b85dd7...e316. Scripts `run_typeB_tw.sh`, `run_typeB_full.sh`, `run_typeB_bt2.sh`; the private copy with recorders is made by `mkinstr_fp.py` (three insertions, no published line changed or removed).

| run | result |
|---|---|
| `FAMILY=T ./typeB 32 4 0 128 400000 1 1` | output identical to `twisted_r32.out`, byte for byte (53,483 bytes) |
| `./typeB 32 4 0 384 400000 1 1` (5 min 23 s) | 384 NODE lines, 4 orbit lines and the line of the classes identical to `typeB_r32.out` |
| the same two commands with the recorders (the 384 nodes: 7 min 8 s; 2,141,988 calls that reached the rounds) | NODE lines identical; maxima as in Section 1, item 2 |
| the twisted family with 400 rounds, recorders | all closed; largest entry of `C` 4,010,000 at 7 blocks, W = 80,200; no wrap: these nodes never have more than 7 blocks at a call |
| `./typeB 32 4 0 0`; `./typeB 32 4 500 600`; `FAMILY=T ./typeB 32 4 0 0` | exit 0, "RESULT: all nodes of the family closed ..."; 384 (128) NODE lines, **none with a closing verdict** |
| `./typeB 32 4 0 2` | the same last line; 2 of 384 NODE lines with a closing verdict |
| twisted family with thread count 0 | NODE lines identical to the stored ones |
| twisted family, threshold `4700 1` | all 128 closed; last line still names 4725 |
| `./typeB 32 4 0 8 2000 0 1 4700 1` (first 8 nodes of the 384, threshold 4700, tree budget 2,000) | exit 1, "NOT ALL NODES CLOSED (4 of 384 nodes not closed at 4725)". **Nodes 0 and 6 are still reported closed by rule (R)**; their best bounds of 32 rounds are 4740.7 and 4740.3. Nodes 2 and 4 closed by the bound (4580.3); nodes 1, 3, 5, 7 not closed |
| `./typeB 32 4 0 8 2000 0 1` (the same at the default threshold) | nodes 3 and 5 closed by the bound at round 7 (4717.0), as in the run of record; nodes 1 and 7 not closed, out of budget (in the run of record their trees have 12,438 and 9,838 nodes) |
| `FAMILY=T ./typeB 32 4 0 128 2000 0 1 4725 0` (denominator 0) | exit 0, first line "threshold 4725/0", the success line; all 128 NODE lines `D 1 round 0` (run of record: 96 at round 0, 16 at round 1, 16 by a tree) |
| `FAMILY=T ./typeB 32 4 0 2 2000 0 1 1 1` (threshold 1); `FAMILY=T ./typeB 0 4 0 2 2000 0 1` (no rounds) | exit 1, "NOT ALL NODES CLOSED (2 of 128 ...)" in both: the comparison of the bound does read the threshold and the rounds |

Two tests of `run_typeB_full.sh` with the full tree budget (threshold 4600 on the twisted family; threshold 4700 on the first 8 nodes) were stopped by me after five minutes each, because every tree runs to its budget of 400,000 nodes; their partial `.err` files are in the zip and their place is taken by the tests with the budget 2,000. Word 6 of the command (0 in those tests, 1 in the commands of record) only adds a printed number (the best bound at the leaves).

## 7. What I did not check

- The mathematics of the bound: that N of line 62 is an upper bound when the weights pass the re-check, and that the three kinds of placement of lines 57 to 61 are all there are (`structure/pruning-bounds.md`, Theorem 1). I read those lines for ranges only. Likewise the construction of the 384 and 128 nodes (lines 66 to 91) and the orbit computation (lines 93 to 105): read, not compared with the definitions of the paper.
- Whether an input exists that makes `C` wrap at R = 362.
- Everything else in the audit: `trichotomy.cpp`, the generator `nclose.cpp` with `ruler.hpp` and `symnode.hpp`, the tree checkers, the list builders, the scripts, the runs of C11 and C12 (its Sections 2.3 to 2.6, 4 apart from the `typeB` rows, 5 apart from the three `typeB` rows, 6). I did not open those sources.
- The audit's own test logs (`deg_tests.log`, `runs_fields.log`) were not compared line by line with mine; where both of us ran the same command the outcomes agree (the four rows of its Section 4.1 on `typeB` that I repeated).
