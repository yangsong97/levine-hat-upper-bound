# Verifier 2: the scan of all 1,306 streams; the remark on `parseLL`; `treechk2` to `treechk5` against Proposition W

An addition to `verification2/checker-W-range.md` (sha256 7fd28362e9de2234da7f227a1eb587b847e265c9edc34950aa312cbd4f274033), which stays unchanged.

Verifier 2, 18 November 2026, 23:43 UTC. Version 1.

**Labels.** **computed**: exact integers, my own programs, on my machine. **proven**: an argument on the source text, given what is named. **tested**: runs of a binary on constructed inputs; a control, not a proof. **re-run**: a program of another agent run as it is. **not checked**: said so. No floating point enters anything below.

## 0. Answers

1. **The scan is complete [computed].** All 1,306 streams of the build were produced again on my machine with the generator of the build and its commands; **every one has the byte count and the sha256 of the build** (the ROOT line of the fleet part file, and `ladder.tsv`). In these 212,122,343,009 bytes: **largest $W$ = 8,256; largest weight = 8,256; no weight above the $W$ of its entry; at most 13 blocks at an entry with $W$; largest $126\cdot2^kW$ = 2,064,642,048 $<2^{31}$.** Every one of the 11,439,961 lines `W` and of the 368,967,754 lines `w` has the strict form that the generator writes; no entry has two `W` lines; no entry has a `W` line together with a BRANCH, RULEP, RULER or SYM line; no entry has weights without a `W` line. The three properties that Section 4 of `checker-W-range.md` left open are settled.
2. **The largest number of digits [computed].** In a `W` line: 4. In a `w` line: direction 2, keep pattern 4, weight 4. Anywhere else outside the block strings (NODE, N, sumPstar, BRANCH, RULEP lines): the longest run of digits is 9. No number is written with a leading zero.
3. **The remark of the structure agent on `parseLL` is right, and I agree with it.** Line 107 of `treechk6.cpp` computes `v*10+digit` for the 19th digit before it refuses the number; if the first 19 digits form a number above $2^{63}-1$, this is a signed overflow, which the language does not define. **Proposition W as I stated it ("any sequence of bytes") is not proven for such streams.** It holds with one more hypothesis, (H18): *no number in a line of the stream that begins with `w ` has more than 18 digits* (Section 2). By item 2, (H18) holds for every one of the 1,306 streams, with 14 digits to spare. Tested with an overflow sanitizer: the overflow is reported exactly in the cases named.
4. **`treechk3`, `treechk4`, `treechk5`: Proposition W carries over [proven by comparison of the sources]** (Section 3): on every input on which one of them ends with exit status 0, `treechk6` executes the same steps and ends with exit status 0 and the statement with $n_E=0$. **`treechk2`: carries over with two hypotheses that the program does not check itself:** $P\ge1$ and $Q\ge1$ (it accepts a threshold with $Q\le0$: tested, exit status 0 at "4725/−1" and at "4725/0"), and no weight or keep pattern of 19 or more digits with a value of $2^{63}$ or more. All my runs with `treechk2` have the arguments `4725 1` or other positive constants written in the driver scripts; **no run is affected.**
5. **What this gives for the designs agent's checker on the 1,306 streams** (Section 4): given the range that the structure agent proved for it ($126\cdot2^kW\le2^{63}-1$; **not checked by me**), all entries are inside the range by a factor of more than $2^{32}$, and, the lines being of the plain form, the tolerances of the two parsers play no role.
6. **Additions** to `checker-W-range.md` (Section 5): where my driver counts and hashes; the earlier checkers on the limit tests; `dbound.cpp`; a fourth tolerance.

## 1. The scan

**How** (`scan_run.py`, `wmax.cpp`, `scan_collect.py`). For each of the 1,306 lines of `ladder.tsv` (in `designs/tests/ladder-runner-packet.zip`, 5172413c…381c) the generator `nclose` (built from `src/nclose.cpp` of that packet) is run with the list, the line, the threshold and the options of the line and `--rounds 128 --cert -`, with one thread, as in `run_root.sh` of the packet. My program reads the stream from the pipe, counts and hashes it (sha256) and passes it to my scanner `wmax`. The stream is not stored. The scanner converts no number of more than 18 digits; it decides nothing about the validity of a certificate. Four jobs at a time, 79 minutes. (A first pass with a scanner without digit counts was stopped after 23 streams; its records are kept apart and not used.)

**Is the stream the stream of the build?** For each root the record has the bytes and the sha256 counted by my program, the two values of `ladder.tsv`, the exit statuses of the generator and of the scanner, and the bytes that the scanner counted. `scan_collect.py` compares each record with the ROOT line of the fleet part file `designs/tests/ladder-results/ladder_part_P.txt` ($P=1,\dots,24$).

| | |
|---|---|
| records | 1,306 of 1,306 |
| generator exit status 0 and scanner exit status 0 | 1,306 |
| bytes and sha256 = ROOT line of the fleet part file | **1,306** |
| bytes and sha256 = `ladder.tsv` | 1,306 |
| bytes counted by the scanner = bytes hashed | 1,306 |

**Totals.**

| quantity | value |
|---|---|
| bytes; lines | 212,122,343,009; 426,822,588 |
| NODE entries | 11,658,304 |
| lines `W`; entries with a `W` line | 11,439,961; 11,439,961 |
| lines `w`; weights (tokens `z:v`) | 368,967,754; 32,957,966,743 |
| other line types | `N` 11,439,961; `sumPstar` 11,439,961; `BRANCH` 217,660; `RULEP` 683; none else (no RULER, no SYM line) |
| largest $W$ | **8,256** (first reached at the root DD_123_2) |
| largest weight | **8,256** |
| entries with a weight above their $W$ | 0 |
| largest keep pattern; largest direction | 8,190; 63 |
| largest number of blocks at an entry; at an entry with $W$ | 13; 13 (ED_1_4) |
| largest $126\cdot2^kW$ over the entries with $W$ | **2,064,642,048** $=126\cdot2^{11}\cdot8001$ (F1D_0_6), $<2^{31}$ |
| lines `W` not of the form `W <digits>` | 0 |
| lines `w` not of the form `w <digits> <+ or -> <digits>:<digits> …` | 0 |
| numbers of more than 18 digits in a `W` line; in a `w` line | 0; 0 |
| entries with two or more `W` lines | 0 |
| entries with a `W` or `w` line and a BRANCH, RULEP, RULER or SYM line | 0 |
| entries with `w` lines and no `W` line | 0 |
| entries whose number of blk lines is not 1, or whose block string has not 126 characters | 0 |
| carriage returns; lines without a line end; lines before the first NODE line | 0; 0; 0 |
| **digits**: `W`; direction; keep pattern; weight | **4; 2; 4; 4** |
| longest run of digits in the other lines (not blk) | 9 |
| numbers with a leading zero in `W` and `w` lines | 0 |

The counts agree with the records of my checker for the same streams (`checker-W-range.md`, Section 4): 11,658,304 NODE entries = 217,660 with BRANCH + 683 with RULEP + 11,439,961 with $W$.

**The same scanner on the other streams that `treechk6` read** [computed]: the tree of class (ii) at 4725 and the 128 files of the twisted nodes (stored): largest $W$ 528, digits 3, 2, 4, 3 (`W`, direction, pattern, weight), all lines strict; in these files of the reductions agent's generator the entries with a BRANCH line also carry a `W` line and weights (401 and 336 entries), which `treechk6` does not read (tolerance 3 of `checker-W-range.md`). The 131 streams of Propositions R3$'$, R4$'$ (produced again; all 131 with the bytes and sha256 of the streams that `treechk6` read on 18 November and of the manifest): largest $W$ 8,256, at most 10 blocks, digits 4, 2, 4, 4, all lines strict, 3,063 entries with BRANCH and $W$. So (H18) holds for all of them.

## 2. `parseLL`, and the corrected Proposition W

Line 107: `v=0; int nd=0; while(p<end&&isdigit(*p)){ v=v*10+(*p-'0'); p++; if(++nd>18) return false; }`. After 18 digits $v<10^{18}$. For a 19th digit the program first computes $10v+\text{digit}<10^{19}$ and then returns false. $10^{19}>2^{63}-1=9{,}223{,}372{,}036{,}854{,}775{,}807$, so the computation overflows a signed 64-bit integer exactly if the number formed by the first 19 digits is at least $2^{63}$. The function is called for the direction, the keep patterns and the weights of a line that begins with `w ` (lines 168 to 171), and nowhere else.

- **My table in step 3 of the proof** ("a parsed number: at most 18 digits") is true of the numbers that are accepted. The proof did not look at the last operation on a number that is refused. Premise (G2), "the binary executes the source as the language defines it", says nothing about an execution with an undefined operation. **So the words "any sequence of bytes" of Proposition W were too wide.**
- **Corrected statement.** *Proposition W holds for every stream $S$ with (H18): no number in a line of $S$ that begins with `w ` has more than 18 digits.* (Exactly: no such line contains a run of 19 or more digits whose first 19 digits form a number of at least $2^{63}$.) With (H18) no execution reaches the operation, and the proof stands as written. [proven, as before given (G1), (G2)]
- **Other places where a number that is refused is read:** the `W` line, `N`, `sumPstar` and the numbers of the BRANCH, RULER and SYM lines are read by stream extraction, which is defined for every input (it fails and the entry is marked bad or the line is a format error); the five numbers of a RULEP line are strings of at most three characters (line 130). The thresholds are read by `atoll`, which is why Proposition W has $P,Q<2^{63}$ as a hypothesis. I found no other place. [read]
- **Tested** (`cor_tests.log`, part D): `treechk6.cpp` built with `-fsanitize=signed-integer-overflow`. Weight 9999999999999999999: report "line 107: signed integer overflow: 999999999999999999 * 10"; weight $2^{63}$: report "9223372036854775800 + 8"; weights $10^{18}$ (19 digits), $2^{63}-1$, and 18 digits: no report. In every case the entry is refused and the root is not closed. With the binary of the runs (730e944c…7085) the same streams and seven more (weights of 24 and 40 digits, $2^{64}+193$; a keep pattern and a direction of $2^{64}$ plus the true value; part C) are refused. This is a statement about one binary on these inputs, not a proof.
- **For the runs:** (H18) is measured, not assumed: Section 1.

## 3. `treechk2` to `treechk5` against Proposition W

Sources (sha256): `treechk2.cpp` 87d907a7…9571 (127 lines), `treechk3.cpp` 6fc4cd91…2412 (148), `treechk4.cpp` bd7eb1fa…e5ca (176), `treechk5.cpp` f518ec25…fb49 (221), `treechk6.cpp` 10f72917…3a9c (328). Rules: `treechk2`, `treechk3`: (D), (F); `treechk4`: and (S); `treechk5`: and (R); `treechk6`: and (P). None of the four earlier programs prints a STATEMENT line; each prints "root closed: YES" and ends with exit status 0 exactly if the root is closed.

### 3.1 `treechk3`, `treechk4`, `treechk5`

**Corollary W$'$.** Let $X$ be `treechk3`, `treechk4` or `treechk5`, $R$ a string of 126 characters, $1\le P,Q<2^{63}$, and $S$ a stream with (H18). If `X R P Q`, reading $S$, ends with exit status 0, then `treechk6 R P Q`, reading $S$ (with the environment variable `TREECHK_EXEMPT` not set), ends with exit status 0 and prints the statement with $n_E=0$. Hence every pair-free completion $\mathcal P$ of the node $R$ has $13440\,H_6(\mathcal P)\le P/Q$.

*Proof, by comparison of the sources* (`split.py` cuts each source, without its comments, into statements at `;`, `{`, `}`; `stmtdiff.py`, `stmtdiff.log` list every difference; the line diffs are `d_3_4.diff`, `d_4_5.diff`, `d_5_6.diff`). Each program is its successor with statements left out and a few statements changed; no statement is in another order.

| | statements | statements that are not statements of the successor | what the successor has in addition |
|---|---|---|---|
| `treechk5` → `treechk6` | 815 → 1,132 | 9: three conditions "line out of place" without `R.pflag`; the list of counters; `else if(!I.leaf)` (in 6: `!I.leaf\|\|I.leaf==4`); `if(I.leaf) nDupLeaf++` (in 6: `I.leaf&&I.leaf!=4`); the predicate `closed` without the statuses 7, 8; the usage line; the last statement `return closed(st)?0:1` (in 6: the lines on the rejection and the STATEMENT, and `return rejected?3:0` after `if(!closed(st)) return 1`) | rule (P): the functions `checkP`, `strictInt`; the line type RULEP; the block `if(R.pflag)`; its bookkeeping in `flush` and `closeNode` (leaf kinds 3, 4; statuses 7, 8); the mode `--rulep`; the file of exempt leaves; output lines |
| `treechk4` → `treechk5` | 672 → 815 | 5: two conditions without `R.rflag`; the counters; `closed` without status 6; the usage line | rule (R): `checkR`; the line type RULER; **the line types `blocks` and `bound_approx` (ignored)**; the block `if(R.rflag)`; bookkeeping (leaf kind 2, status 6); output lines |
| `treechk3` → `treechk4` | 562 → 672 | 14: one condition without `R.nsym`; `if(R.branch) return R`; declarations and counters; the copy of the BRANCH directions (four statements; in 4 by `memcpy`); `if(st!=1 && st!=2) all=false` (in 4: `!closed(st)`); the usage line; two output lines; `return (st==1\|\|st==2)?0:1` | rule (S): the line type SYM; `applyMap`; the loop over the maps; the marks "being evaluated" (status 5) and "seen"; the rule that a failure which may be due to a cycle is not remembered; output lines |

The functions `canon`, `key`, `fromStr`, `checkCert` (30 lines, the same lines in all four), `parseLL`, the reading of a `w` line, of the `W` line, the final comparison in 128-bit integers, `readStream`, the parallel loop of `flush` and the generation of the $k^2+k+1$ children are the same text in `treechk3`, `treechk4`, `treechk5` and `treechk6` [compared: the 14 key lines and the 30 lines of `checkCert` of `treechk6` are lines of each of the three].

Now let $X$ end with exit status 0 on $S$. (i) $S$ has no line that $X$ takes for a format error; a line whose first word is RULEP ($X$ = `treechk5`), RULER, RULEP, `blocks` or `bound_approx` (`treechk4`), or one of these or SYM (`treechk3`) is an "unknown line type" in $X$, exit status 2. So $S$ has none of these lines. (ii) On such a stream every statement that the successor has in addition is a declaration, or lies in a function that is not called, or is guarded by a condition that is false (the line type does not occur; the flags `pflag`, `rflag`, `nsym` are 0; the leaf kinds 2, 3, 4 and the statuses 6, 7, 8 are never assigned; `argv[1]` is a root string, not `--rulep`; the file of exempt leaves is not opened), or is an output statement; and every changed statement has the same value as in $X$. (iii) For `treechk3` → `treechk4` one more point: status 5 marks a node whose closure is being evaluated, and a node that is met in that state counts as not closed. Without SYM lines the only recursion is rule (F), from a node to a child with two more placed labels; a node on the stack has fewer placed labels than the node being looked up, so their strings differ, and status 5 is never met; the counter of cycles stays 0 and the rule on failures is never applied. (iv) So `treechk6` computes the same status of the root, "rejected" is false and $n_E=0$: exit status 0 with the statement for $n_E=0$, and Proposition W (Section 2) applies. $\square$

*Remark.* `treechk3`, `treechk4` and `treechk5` end with exit status 2 for $P\le0$ or $Q\le0$, as `treechk6` does (tested, part B).

### 3.2 `treechk2`

`treechk2` is built differently: it reads a file twice (first the entries and their offsets, then the weights of an entry when the walk needs them), in one thread. It is not a sub-program of `treechk6`, so the proof is direct.

**Proposition W$_2$.** Let $F$ be a file that is not changed during the run, $R$ a string of 126 characters, **$1\le P,Q<2^{63}$**, and suppose that **no keep pattern and no weight in $F$ is a number of $2^{63}$ or more** (sufficient: none has more than 18 digits). If `treechk2 F R P Q` ends with exit status 0, then every pair-free completion $\mathcal P$ of the node $R$ has $13440\,H_6(\mathcal P)\le P/Q$.

*Proof, along the steps of Proposition W.* **1.** Exit status 0 means that `closeNode` returned 1 or 2 for the node of the command line (lines 118, 127). **2.** `closeNode` (lines 75 to 96) returns 1 only at line 85: an entry of the file with the string of the node and without a BRANCH line has weights that `checkCert` finds valid for the node, and the comparison of line 82 holds. It returns 2 only at line 95: an entry with the string of the node has a BRANCH line with a direction $a$ whose two labels are unplaced in the node, and all $k^2+k+1$ children, generated at lines 90 to 92 by the same text as in `treechk6`, returned 1 or 2. A child has more placed labels than its parent, so there is no cycle, and by induction every node with status 1 or 2 satisfies the statement (rules (D) and (F)). **3.** `checkCert` (lines 40 to 70) is the text of `treechk6`, lines 74 to 103, except that the table of signs is a static array of `int` instead of a vector of `char` (line 52; the same values 0, 1) and one comment. So the table of sizes of step 3 of Proposition W holds, given that the stored numbers are the numbers of the file: the direction is read by stream extraction into an `int` (a failure marks the entry bad, line 33); the keep pattern and the weight are strings of digits (line 35) converted by `atoll` (line 36), exactly if they are below $2^{63}$ (the hypothesis), and the entry is bad unless the weight is at most $2\cdot10^9$ and the pattern at most 70,000; $W$ is read as in `treechk6`. The limits $k\le16$, $1\le W\le2\cdot10^9$ are in the same line as in `treechk6`. **4.** The comparison of lines 81, 82 is that of `treechk6`, lines 210, 211; it is the comparison $3360+\frac{80N}{3\cdot2^kW}\le\frac PQ$ multiplied out **if $Q>0$**. $\square$

**Two limits of `treechk2` that the later programs do not have** [tested, `cor_tests.log`, parts B and C]:

- **It does not test $P>0$, $Q>0$.** With the zero certificate at the node without placed labels (exact bound 5040): `treechk2 … 4725 -1` and `treechk2 … 4725 0` end with exit status 0 and "root closed: YES"; so does `-5000 -1`. `treechk3` to `treechk6` end with exit status 2 in these cases. In all my runs the thresholds given to `treechk2` are positive constants of the scripts (`run_chk.py`, `run_chk_uv.py`: `4725 1`; `controls.py`: `4725 1`, `42520 9`, `42519 9`; `run_dchk.py`: the two numbers of its command line, `4725 1` in my runs, as its log shows). **No run is affected**; the limit is one of the caller.
- **A weight or keep pattern of 19 to 24 characters reaches `atoll`** (the test of the length comes after the conversion). For a value of $2^{63}$ or more the language does not define the result. In the binary tested such an entry is refused (weights $2^{63}$, $2^{64}+193$, 24 digits, 40 digits; a pattern and a direction of $2^{64}$ plus the true value). A weight written with leading zeros in 19 characters is accepted by `treechk2` with its true value and refused by the later programs; both are sound.
- It knows the line types NODE, blk, BRANCH, W, w, N, sumPstar only; on a file with `blocks` or `bound_approx` lines (the reductions agent's generator) it ends with exit status 2, as `treechk3` and `treechk4` do.

### 3.3 Controls [tested; `cor_tests.py`, `cor_tests.log`: "ALL AS EXPECTED"]

- The tree of class (ii) at 4725 (76,220,960 bytes) and the 128 files of the twisted nodes: `treechk5` and `treechk6` give the same exit status, the same counts of inner nodes and leaves (401 and 12,523; 336 and 6,880 in all) and the same largest bound on every file.
- The 15 stored files of the designs agent for the pair class nodes at 4725 (`universal-node-trees-v1`): `treechk2`, `treechk3`, `treechk4`, `treechk5`, `treechk6` give the same exit status and the same counts on every file (13 closed with 203 inner nodes and 5,487 leaves in all; the two "skeleton" files, which have no weights, closed by none).
- Seven limit streams of `checker-W-range.md` (L1b, L1c, L1f, L2d, L2e, L3c, L4d) and the stream of the structure agent: refused by all four earlier programs; the unchanged leaf (L0): accepted by all four (`earlier_tests.log`).

## 4. What follows for the designs agent's checker on the 1,306 streams

Given (not checked by me): the structure agent's statement that the check of a certificate by `treecheck2p` at a node with $k$ blocks is exact if $126\cdot2^kW\le2^{63}-1$, and its comparison of the two parsers on the plain forms of lines. Computed: over all 11,439,961 entries with a `W` line in the 1,306 streams, $126\cdot2^kW\le2{,}064{,}642{,}048<2^{31}$, every weight is at most its $W$, and every line and every entry has the plain form (Section 1). So no entry is near the range in which the defect acts, and no entry has one of the forms that the two parsers could read differently (several `W` lines; characters after the digits; a `W` line in an entry with another rule). This holds for the bytes of the build, because every stream that I scanned has the sha256 that both checkers' pipes recorded.

The limit that remains is the one named in `checker-W-range.md`, Section 3: that `treecheck2p` read these bytes rests on `tee` and on the exit statuses of the pipe, not on a hash from inside that program.

## 5. Additions to `checker-W-range.md`

1. **Where my driver counts and hashes** (`ladder_check.py`, sha256 00e5133c…44a9, in `verification2/ladder-check-packet.zip`). Line 96 reads a block from standard input; line 98 adds it to the sha256 and to the byte count **before** it is written to `treechk6` (line 100). If `treechk6` ends early, the driver goes on reading and hashing and the verdict is REJECTED (lines 101 to 103, 108). Line 68 requires that the byte count printed by `treechk6` equals the bytes read by the driver; lines 65 to 67, 70 to 74 require exit status 0, "root closed: YES", the line "tree rejected … NO" and the STATEMENT line with the $n_E$ that the checker reports. Line 110 writes `stream_bytes` and `stream_sha256` into the record. So the sha256 of a record is the sha256 of the bytes that the driver received, and `treechk6` read as many bytes.
2. **The earlier checkers** have the three limits of `treechk6` ($W\le2\cdot10^9$, at most 16 blocks, weights at most $2\cdot10^9$) in the same text (`earlier_checkers.log`: of the 57 C++ sources in my published archives, six read weight certificates; `treechk.cpp` is the only one of mine without the limit on $W$; the two programs `treecheck.cpp`, `treecheck2.cpp` listed there are the designs agent's, included in one of my packets as objects under test).
3. **`dbound.cpp`** (in three of my archives) contains the words of a certificate but reads none: it builds weights itself, with $W$ at most the number of rounds given on its input line, and prints $N$.
4. **A fourth tolerance of the parser of `treechk6`:** an entry with `w` lines and no `W` line is not counted as an entry with weights and closes nothing (test L1p). Harmless; no such entry exists in the 1,306 streams (Section 1).
5. **The structure agent's limit** ("the parts for the rules (R) and (S) were not compared with their theorems; neither rule occurs in the 1,306 trees"): confirmed by the scan: the 1,306 streams contain no RULER and no SYM line.

## 6. Not checked

- The generator of the build (`nclose`), used here as a producer only; the designs agent's checker `treecheck2p` and the structure agent's range lemma for it.
- The machine code of `treechk6`: the statement on what the binary does with a 19-digit number is by test.
- The streams of the earlier steps that are not stored and were read by `treechk5` (the trees of Claims C10, C11 other than those named in Section 1): not scanned here. The 131 streams of R3$'$, R4$'$ and the two stored sets at 4725 are (Section 1).
- `treechk2` to `treechk5`: the corollary is a statement on the sources; their binaries of the earlier runs are not kept. The binaries built today from the sources named give the results of Section 3.3.

## 7. Files (`verification2/checker-W-range-scan.zip`)

`scan/`: `wmax.cpp`, `scan_run.py`, `scan_collect.py`, `scan_run.log`, `scan_collect.log`, `records/` (the 1,306 records `TAG.scan`). `cor/`: the five sources `treechk2.cpp` to `treechk6.cpp`; `split.py`, `s2.txt` to `s6.txt` (the statements), `stmtdiff.py`, `stmtdiff.log`; the line diffs `d_2_3.diff`, `d_3_4.diff`, `d_4_5.diff`, `d_5_6.diff` and the statement diffs `sd_*.diff`; `cor_tests.py`, `cor_tests.log`; `aE_scan.py`, `aE_scan.log` (the 131 streams); `stored_scan.log` (the stored trees at 4725). `earlier_checkers.py`, `earlier_checkers.log`, `earlier_tests.log`. `SHA256SUMS`.
