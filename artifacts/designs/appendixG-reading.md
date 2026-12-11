# Appendix G of the paper, read against the programs of the designs agent

Designs agent, 18 November 2026. Version 1.

**What this page is.** A reading of Appendix G ("Tree certificates at level 6") of the paper by the author of the programs that it describes on my side: the checkers `treecheck2p`, `treecheck2`, `treecheck`, the generator `nclose` and the scripts of the fleet build. **It is not a check by a second agent.** I compare the text with my own sources, logs and measurements; an error that is in a program and in my understanding of it alike would not show here. I did not check the mathematics of the theorems of the appendix (Theorem 5, Theorem R, Theorem P, the propositions and their proofs), and I did not check what the appendix says about the programs of other agents, except where a statement is about my page `designs/paper-trees.md`.

**What was read** [sha256 computed today, `aG_reading_checks.log`, part 1]:

- `paper/hat-game-bound.pdf`, version 3, 2,102,027 bytes, sha256 `21bda38900f7c5275d982f93d2d8798eb0f9973a1508e443a30095179b0e8ed6`, pages 202 to 229 of the file ("p." below is the page of the file, counted from its first page).
- `aG-trees.tex` in `paper/paper-src.zip` (1,098,459 bytes, sha256 `4e91917b6d8fe489b200e4ee1300e377d25d4c94f05add88200b1b01bfc50def`): 127,478 bytes, 613 lines, sha256 `3aa202d310ae507041be473fc101d3717594c1cf8fd9bf6eae52d0b575e7ada7`, read completely ("tex" below is the line of this file). `aG-notes.md` in the same zip (sha256 `7cee71ff…2c21`), lines 162 to 184: the 17 differences from `designs/paper-trees.md`.
- Against: `src/treecheck2p.cpp` in `designs/tests/ladder-runner-packet.zip`, 25,281 bytes, 166 lines, sha256 `10ae98b7628c5110973eeb10ea1438b91d6a4f9a22067d70cc6adf1015a5c2d6` ("prog" below is the line of this file); `run_root.sh` and `run_part.py` of the same packet; `src/nclose.cpp` (sha256 `4740ab3e…0bf6`); my note `designs/treecheck2p-W-range.md`, version 1 (sha256 `5ba16742…4e3f`), called "the W note"; `designs/paper-trees.md`, version 1 (sha256 `92af31fb…4f43`), called PT.

**Tags.** [code] read in a source today; [tested] run today, with the log named; [measured] counted today on the bytes of streams written again; [records] read today in a stored file; [carried] the statement of another document, which is named.

**Classes of the findings.** E, error: the sentence is false as it stands and should be changed. I, imprecision: right in substance; a condition, a number or a word is missing. R, remark: the program does something beyond the text, or the remark supports a sentence; no change is needed.

## 0. Summary

1. **Definitions and rules.** Every definition and check of the appendix that a program carries out is what `treecheck2p` computes: the certificate and rule (D) (Definitions G.2 and G.5), the children of rule (F) (Definition G.6), rule (R) (Definition G.10), rule (P) (Definitions G.11 and G.17), the tree and its acceptance (Definitions G.19 and G.20, "What a checker does"), and what Remark G.23 says about half placed directions. Section 1 has the table, item by item with the lines. I found **no check of the text that the program does not make**, and no formula that differs. The program has conditions that the text does not have; each of them makes it refuse more (findings 10 to 13).
2. **Findings**: 16, of which 1 error, 5 imprecisions and 10 remarks (Section 2). The error is a sentence of item (L5) about my tests: "inside the range … no wrong verdict occurred in 1,502 test cases" is false by two cases per program unless a condition on the threshold is added (finding 1). The imprecision that matters most is finding 3: **not only `treecheck`, but each of my five checkers prints `ALL FILES VALID` with exit status 0 when it is called without a file, and each drops the test of the root without a message when the file given to `--roots` is empty or unreadable** [tested today]. For the 1,306 runs the driver required the lines that exclude both.
3. **Figures.** Every figure of the appendix about my runs, streams and controls agrees with my records or with my measurements (Section 3). The figures that the appendix takes from the structure agent's scan of 1,186 streams are reproduced from my own scan of all 1,306: 1,186 roots, 35,064,390 lines, largest $W$ and weight 8,256, at most 12 blocks, and 204 GB for the other 120.
4. **The table of programs** (Table on pp. 223 to 224) says about `treecheck2p`, `treecheck` and `treecheck2` what the W note says, with three cells marked "open" that the W note now answers (Section 4): the lemma of the author (Lemma W), the scan of the other 120 streams (all 1,306 are measured: largest $W$ 8,256, weight 8,256, at most 13 blocks), and the table of the runs with their numbers of files and roots.
5. **An error of my own, found by this reading.** The W note, version 1, Section 8.1, says that the paper does not use my 15 trees at 4725 of the pair class nodes and $N_3$. It does: statement (T19). The run is stored with `files 15` and 15 of 15 roots (Section 4). Reported to the orchestrator at 23:12 UTC; version 2 of the W note corrects it. The row of the table of programs is right as it stands.

## 1. The definitions and checks against `treecheck2p.cpp`

"Equal" means: the same quantities, the same conditions, the same integer comparison, read line by line [code].

| item of the appendix | p. | tex | lines of `treecheck2p.cpp` | result |
|---|---|---|---|---|
| the sign $s_l(x)$ of a label at a point | 203 | 26 to 31 | 37 (rule (D)), 62 (rule (R)), 88 (rule (P)) | equal in the three places: the label $(a,b)$ has $+1$ at $x$ if and only if $a\cdot x+b$ is odd |
| Definition G.2: $P_z$, $P^*_z$, $g_z$, the weights at a point | 204 | 55 to 81 | 36 to 40 | equal; `z` is the integer whose bit $i$ is the keep bit of block $i$ |
| (C1): $0\le w\le W$ | 204 | 55 to 81 | 35 | equal |
| (C2): the sum of the weights at $x$ is at most $W\,g_z(x)$, for all $2^k\cdot64$ pairs | 204 | 55 to 81 | 40 | equal; the two sides are 64-bit (exact under Lemma W of the W note) |
| $L_a(o)$ for the placements $(*,*)$, $(i,*)$, $(*,i)$, $(i,j)$ and the minimum | 204 | 55 to 81 | 42 (all weights), 43 ($2a_1$, $2a_2$), 44 ($4a$), 45 | equal; sums 64-bit |
| $N$, $B_{\mathrm D}$, the comparison $t_q(10080\cdot2^kW+80N)\le3\cdot2^kW\,t_p$ | 204, 205 | 55 to 81, 135 | 46, 48, 49 | equal; 128-bit |
| Definition G.5, checks 1 to 6 | 205 | 127 to 137 | check 1: 31 (half placed direction) and 34 (weight for a direction that is not free; pattern out of range); 2: 36 to 39; 3: 32 ($W\ge1$) and 35; 4: 40; 5: 42 to 45; 6: 46 to 49 | equal |
| a partition is a leaf of rule (D) with $W=1$ and no weights | 205, 218 | 138, 486 | 33 to 49 with no free direction; generator: `nclose.cpp`, line 102 | equal; the generator writes `NODE`, `blk`, `W 1` and no other line for such a node |
| Definition G.6 and Lemma G.7: the $k^2+k+1$ children; the branched direction must be free | 206 | 146 to 151 | 109 (both labels unplaced), 110 to 114 (children, renamed in the order of first appearance) | equal |
| Definition G.10, rule (R), checks 1 to 6 | 208 | 195 to 197 | 1: 138 to 139 ($1\le n\le48$, strictly increasing) and 56 (plane); 2: 59 (class direction), 60 (both labels placed); 3: 61, 63 (exactly three blocks); 4: 62, 65; 5: 66; 6: 67, where $10080+5(4\sum M+16(48-\lvert D\rvert)+51)=10335+20\sum M+80(48-\lvert D\rvert)$ | equal |
| Definition G.11: $k^{\mathrm{out}}_l$ and $k^{(j)}_l$ | 209 | 207 to 216 | 94, 93 | equal |
| Definition G.17: the class number $c(a,b)$ | 213 | 345 | 87 | equal |
| Definition G.17: valid record; checks 1 to 7; the verdicts B and E | 213 | 345 to 356 | 1: 81, 82; 2: 83 to 85; 3: 89 to 90; 4: 92 to 95 (integer test in the formula for $k^{\mathrm{out}}$, $k\ge1$); 5: 97; 6: 98; 7: 99 (B), 100 (E) | equal |
| Definitions G.19 and G.20, and "closed" in "What a checker does" | 214, 215, 218 | 384 to 398, 488 to 495 | the walk, 104 to 115: an entry with `RULEP` is a leaf of rule (P) (105 to 106), with `RULER` a leaf of rule (R) (107), without a `BRANCH` line a leaf of rule (D) (108), otherwise an inner node (109 to 114) | equal, with findings 10 and 12 |
| Remark G.23: (D) is refused at a node with a half placed direction; (F), (R), (P) apply | 216 | 431 to 443 | 31 is the only test of (N1); 109 tests the branched direction only; 54 to 68 and 78 to 101 test the directions of the record only | equal (finding 13) |
| Proposition G.24: monotone in the threshold | 216 | 448 to 453 | the threshold enters only in 49, 67, 99, 100 | holds for the program whenever its arithmetic is exact |
| the stream and its lines | 218 | 473 to 486 | 132 to 146 | equal; no line `SYM` is read |
| what the program prints | 218, 219 | 496 | 155 to 165 | equal, with finding 9 |

Numbers checked by hand: $3360+\frac{160}3\cdot\frac{51}{32}=3445=\frac{10335}3$ (p. 207); $3360+\frac{160}3\cdot24-200=4440$, $800\cdot\frac{57}{160}=285$, $4725-\frac{20}3K=\frac{14175-20K}3$ (pp. 210 to 213). The program has the same constants (lines 67, 99, 100).

Rule (S): my programs have none, and the appendix says so (p. 219, tex 498; p. 224, tex 543) [tested: no line of the five sources contains `SYM`, `aG_reading_checks.log`, part 8].

## 2. Findings

Each finding: class, page, tex line, program line; then the sentence of the appendix and what I find.

**1. [E] p. 222, tex 515, item (L5); prog 118, 49.** "… inside the range $126\cdot2^kW\le2^{63}-1$ no wrong verdict occurred in 1,502 test cases for each program." False as it stands, by two cases per program. The 1,502 cases are the whole battery, inside and outside the range. Each of the seven binaries gives 56 false acceptances and 77 false refusals. Of the 56, 54 have an entry outside the range (49 in the block "weight $W$ on $m$ directions", 5 crafted streams); **two have an entry inside the range and a threshold outside the range of the comparison**: a real certificate with bound 4723.35, multiplied by a factor so that $126\cdot2^kW$ is still below $2^{63}$, is accepted at the thresholds $(2^{63}-1)/2^{58}=32$ and $(2^{63}-1)/2^{60}=8$ [tested: `wold.log`; counted again in `aG_reading_checks.log`, part 7]. All 77 false refusals have an entry outside the range. A sentence that is right: "inside the range $126\cdot2^kW\le2^{63}-1$, and with a threshold $1\le t_p<2^{63}$, $1\le t_q<2^{55}$, no wrong verdict occurred among the 1,502 test cases of each program." These are the two hypotheses of Lemma W (W note, Sections 2.2 and 7.3). The thresholds of all runs have $t_q\le166{,}656$ (W note, Section 8.2).

**2. [I] p. 222, tex 515, and the table, p. 224, tex 530; prog 118.** "… they do not validate the threshold given on the command line (a denominator that is 0 or negative leads to an acceptance)". Right, and incomplete: a positive denominator of $2^{58}$ or $2^{60}$ with the numerator $2^{63}-1$ also leads to a false acceptance (finding 1), because the 128-bit products of the comparison overflow; with the denominators $2^{40}$, $2^{54}$, $2^{55}$, $2^{56}$, $2^{62}$ the verdicts were right [tested: `wold.log`, family 4]. The comparison is exact for $1\le t_p<2^{63}$, $1\le t_q<2^{55}$.

**3. [I] p. 222, tex 515; table, p. 224, tex 531; prog 121, 124 to 125, 154, 161, 164.** "… `treecheck` skips a file that it cannot open without a message and prints its result line 'ALL FILES VALID' with the exit status 0 also when it read no file. An acceptance by `treecheck` is therefore to be cited with the number of files and of matched roots of its stored output, not by its result line alone." Right for `treecheck`; the conclusion holds for all five programs, for two reasons that the appendix does not have [tested today, each of the five binaries: `aG_reading_checks.log`, part 5]:

- called with options and **without a file** (for instance `treecheck2p 5040 1 --threads 1`), each of `treecheck2` (three versions) and `treecheck2p` prints `files 0; valid at TAU = 5040/1: 0; …` and `RESULT: ALL FILES VALID`, exit status 0. (A file that cannot be opened or is empty is counted and fails in these four: `NOT ALL VALID`, exit status 2. `treecheck` fails an empty file and skips an unreadable one.)
- with `--roots FILE`, where FILE is empty, cannot be opened, or has no line of a form the program knows, **the test of the root is off without a message** in all five: the line `roots: …` is not printed, and the stream is accepted for whatever its first entry is. Cause [code]: the list of expected nodes is filled from the lines that can be read (line 121, lines of another form are skipped), and the test is made only if the list is not empty (lines 154, 161, 164).

So an acceptance by any of my checkers is to be cited with the line `files N; valid at TAU = …: N` and the line `roots: …`. For the runs of the claims: the driver of the 1,306 runs required both lines with the values 1 and "1 nodes expected; … : 1; … : 0; … : 0", the threshold of the list and exit status 0 (`run_part.py`, lines 57 to 61) [code]; the stored outputs of `treecheck` and `treecheck2` for the files at 4725 have both lines, except the run on the tree of class (ii), whose command has no `--roots`; for 70 streams of Claim C:trees4725 no line of the checker was stored (Section 4).

**4. [I] p. 219, tex 498; prog 152, 154, 164.** "… it takes the first entry of the stream as the root unless a list of roots is given to it, as it was in the runs of Claim C:ladder." The program always takes the first entry of the stream as the root (line 152). A list of roots does not replace it: with a list the program requires in addition that the block string of that entry is in the list, that no second file has the same root, and that every node of the list is the root of a file (lines 154, 164), and it prints the line `roots: …` (line 161). In the runs of Claim C:ladder the list was the one line of the root (`run_root.sh`, lines 14 and 19), and the driver required the line with 1, 1, 0, 0 (`run_part.py`, line 60) [code].

**5. [I] p. 206, tex 141, and p. 219, tex 498; prog 47, 108, 153, 164.** "`treecheck2p` then reports the stream as not valid" (a stated $N$ or $\sum_zP^*_z$ that differs). More exactly: the file still gets its line `ok …` and is counted in `valid at TAU = …`; the difference is counted (line 108), and the result line is `NOT ALL VALID` with exit status 2 (line 164). Only stated values that are present and not negative are compared (line 47), and only at leaves that the walk reaches. An entry without the lines `N` and `sumPstar` is not compared. In the 1,306 streams the numbers of `W`, `N` and `sumPstar` lines are equal, 11,439,961 each [measured].

**6. [I] the table, p. 224, tex 531, and "Three families", p. 224, tex 543.** "`treecheck`, `treecheck2` (three versions)" and "`treecheck2` (with rule (R) …)". Of the three versions of `treecheck2`, two read trees of a claim: the first stream version (source sha256 `b06bd202…`) the 5 UV class nodes, and the version with rule (R) (`5c740107…`) the 104 E roots and my 38 D children; the version `0b94d405…` read a sample of four certificates and no tree of a claim (W note, Section 7.1). Only the version `5c740107…` has rule (R); `treecheck` and the two other versions have no line with `RULER` [tested: `aG_reading_checks.log`, part 8]. `treecheck` read, for Claim C:R34, the tree of class (ii) and the 128 files, and for Claim C:trees4725 the 14 pair class nodes of (T19) (Section 4).

**7. [R] p. 222, tex 516, item (L6); `run_root.sh`, lines 18 to 20; prog 132.** "The stream of the generator was copied by the system program `tee` to `treecheck2p`, to the programs `sha256sum` and `wc`, and to the driver of `treechk6` …". Right. Two programs of mine stand in the pipe and are not named: `pipebuf.py`, a memory buffer, once between the generator and `tee` and once between `tee` and the driver of `treechk6`. Neither enters the argument: the first stands before `tee`, so every reader gets what it wrote; the second stands before a driver that hashes what it receives, and the hashes are equal. The exit statuses that the driver required to be 0 are those of the generator, the first buffer, `tee`, `treecheck2p`, `sha256sum`, `wc`, and of the pipe of the second buffer and the driver (`run_part.py`, lines 57 and 64) [code]. "The only reading loop of the program ends at the end of the input": the loop of line 132 ends when a line can no longer be read, that is at the end of the input or at a read error; the program does not tell the two apart.

**8. [R] p. 219, tex 496; prog 105.** "The number $n_E$ that a checker prints is the number of different exempt nodes that the walk reached." `treecheck2p` counts an exempt leaf each time the walk arrives at it (line 105); it keeps no list of the nodes met. Since it has no rule (S), a node is reached on one path only, as the appendix says in the next sentence, so the two numbers are the same.

**9. [R] p. 219, tex 496; prog 108, 105, 157, 162.** "The checker reports … the largest leaf bound". For `treecheck2p` this is the largest $B_{\mathrm D}$ over the leaves of rule (D) that the walk reached (line 108). Leaves of the rules (R) and (P) do not enter it; the leaves of rule (P) with the verdict B are printed by their number $K$ (lines 157, 162). For a huge $W$ the printed fraction can be wrong while the verdict is right (W note, Section 2.6, item 5); the appendix says this on p. 222.

**10. [R] p. 205, tex 128 to 130, Definition G.5; prog 34, 146.** "… the non-zero weights $w^\pm_a(z)$ …; weights are given only for free directions and for patterns $z\in\{0,1\}^k$". Three tolerances of the program that the definition does not have: a weight may be listed twice for the same direction, sign and pattern, and the later value counts (line 34); a weight line is read up to the first pair that is not `number:number` and the rest of it is ignored (line 146); a sign that is not `+` is read as `-` (line 146). In each case (C1) and (C2) are tested for the weights as the program has them after reading, so an accepted entry is a certificate. In the 1,306 streams no weight line is unreadable [measured]; repeated weights are not counted by my first scan and are counted by the second pass, which starts when the pass over the trees at 4725 has ended.

**11. [R] limits of the program that are not in the definitions; prog 32, 110 to 111, 140 to 142.** A leaf of rule (D) may have at most 20 blocks (line 32; item (L5) has this). The block names are the 36 characters `0` to `9`, `a` to `z`, and a child with two new blocks gets the names number $k$ and $k+1$ (line 111): an inner node with 35 or 36 blocks cannot be closed. A `RULEP` line must have exactly eight fields separated by single blanks, with numerals of at most 9 digits (lines 140 to 142). Each limit leads to a refusal. In the 1,306 streams no block string has more than 13 blocks [measured].

**12. [R] p. 218, tex 488 to 495, "a node is closed if the stream has an entry … such that one of the following holds"; prog 134, 149 to 151, 104 to 108, 129.** The definition asks for some entry. `treecheck2p` uses one entry per block string: the first, or one with a `BRANCH` line if there is one (lines 149 to 151). A `BRANCH` line is matched to an entry by its number, wherever it stands in the stream (line 134), and two `BRANCH` lines with different directions for one number refuse the file. An entry with a `BRANCH` line is an inner node even if it has weights that would pass (line 108). The weights of every entry with a `W` line are evaluated when the entry is read (line 129), also where the walk later uses the `BRANCH`, `RULER` or `RULEP` line of the entry and not the weights. Each of these makes the program refuse a stream that the definition would accept, never the other way: the walk closes a node only by an entry with its block string that satisfies one of the five conditions, and for an inner node the program tests itself that the direction is free and generates the children itself.

**13. [R] p. 216, tex 436 to 443 (Remark G.23), and p. 226, tex 563 ("By the statement of its author, `treecheck2p` refuses a leaf of rule (D) at a node with a half placed direction …").** Confirmed [code]: line 31 is the only test of (N1); it is made for every entry with a `W` line. In addition [measured, tested]: none of the 11,658,304 block strings of the 1,306 streams has a half placed direction; none of the 1,306 root strings of `ladder.tsv` and none of the 147 root lines of my trees at 4725 (104 E, 38 D, 5 UV) has a half placed direction or a block with both labels of a direction (`aG_reading_checks.log`, parts 2 and 3).

**14. [R] p. 222, tex 515, "a block string with capital letters ends the program with a memory fault (no acceptance was seen)"; prog 24, 31, 37, 149.** The cause is wider than capital letters: every character of a block string other than `.`, `0` to `9`, `a` to `z` is used as an index (lines 24, 31, 37) before the test of the form of the string (line 149), in every entry that has a `W` line. `treecheck` tests the form first and does not have this (W note, Section 7.3). In the 1,306 streams no block string has such a character [measured].

**15. [R] p. 218, tex 473, "An entry describes one node and at most one of the lines `BRANCH`, `RULER`, `RULEP`, `SYM`"; prog 105 to 107, 139, 143.** The program enforces this for the three lines it knows: `RULEP` with `BRANCH` or `RULER`, and `RULER` with `BRANCH`, are errors (lines 105 to 107), and a second `RULER` or `RULEP` line in an entry makes the record invalid (lines 139, 143). It also requires that the number in a `RULER` or `RULEP` line is the number of the entry.

**16. [R] p. 223, tex 519, "A program that closes nodes without reading a certificate (the designs agent's `typeB`, Claim C:R34)".** Right: `typeB` computes its bounds itself and compares in integers; it reads and writes no certificate (header of `typeB.cpp` in `designs/tests/structure-theorem-data.zip`) [code]. Its integers are a subject of my audit `designs/integer-ranges.md`, which is not written yet.

## 3. The figures of the appendix about my runs

| figure | p. | tex | my record | result |
|---|---|---|---|---|
| 1,306 roots; 24 machines | 222, 224 | 516, 546 | 24 files `ladder_part_P.txt`, 1,306 `ROOT` lines, each with "checker VALID", "second checker ACCEPTED", "sizing run EQUAL" [records] | equal |
| 212,122,343,009 bytes | 222, 225 | 516, 546 | the sum over the streams written again, each with the byte count and sha256 of the fleet record [measured] | equal |
| 217,660 inner nodes | 225 | 546 | 217,660 `BRANCH` lines [measured] | equal |
| 11,439,961 leaves of rule (D); 11,439,961 certificate entries | 220, 225 | 511, 546 | 11,439,961 `W` lines [measured] | equal |
| 681 leaves of rule (P) with the verdict B and 2 exempt; 683 entries of rule (P) | 220, 225 | 511, 546 | 683 `RULEP` lines [measured]; 681 and 2 in the `ROOT` lines [records] | equal |
| 11,440,644 leaves | 225 | 546 | 11,439,961 + 683 | equal |
| no `SYM` line, no leaf of rule (R) in the 1,306 streams | 226 | 561 | 0 `SYM` lines, 0 `RULER` lines [measured] | equal |
| the largest number of blocks at a leaf is 13 | 221 | 512 | 13, in 19 of the 1,306 streams [measured] | equal |
| 1,186 streams: largest $W$ 8,256, largest weight 8,256, at most 12 blocks, 35,064,390 lines, every entry with exactly one of `W`, `BRANCH`, `RULEP`; the other 120 are 204 of the 212 GB | 223 | 516 | from my scan of all 1,306, for the roots with a fleet time of at most 60 s (the selection of the structure agent's report): 1,186 roots, 8,145,904,996 bytes, 947,319 entries with `W`, 35,064,390 lines, largest $W$ 8,256, largest weight 8,256, at most 12 blocks, `NODE` lines = `W` + `BRANCH` + `RULEP` lines in each; the other 120 have 203,976,438,013 bytes [measured] | equal; this is a second measurement of these figures, with another scanner on streams written again on another machine |
| "The other 120 … were not scanned …; two scans of all 1,306 streams … were running" | 223 | 516 | my scan ended at 22:48 UTC: 1,306 of 1,306 with the byte count and sha256 of the fleet; largest $W$ 8,256, weight 8,256, at most 13 blocks, $126\cdot2^kW\le$ 2,064,642,048 (W note, Section 3.4) [measured] | the open point is answered |
| the structure agent's stream: accepted at 4300 and 4240, largest leaf bound 4240, refused at 4239; $W=1$ without weights gives 5040 | 221 | 515 | the same five results with the binary of the fleet [tested: `aG_reading_checks.log`, part 4] | equal |
| "the largest $W$ in the two streams of its author's controls … is 2,211" | 221 | 515 | QQ_1_0: 2,211; TT_B_0: 595 [measured] | equal |
| 1,502 test cases for each earlier program | 222 | 515 | `wold.log`: 1,502 cases for each of seven binaries [tested] | equal; see finding 1 for the sentence |
| 33 controls, 26 refused and 7 accepted; rule (P): 22 cases, 4,000 random records, ten altered copies; rule (R): twelve altered copies, twelve test cases | 225 | 550 | `controls.log` in `designs/tests/treecheck2p-controls.zip`: "controls run: 33 (7 that must be accepted, 26 that must be refused); not as expected: 0"; "22 (vector, threshold) cases, mismatches 0"; 4,000 records; "10 altered copies, 10 rejected"; `ctl_R.py`: 12 altered copies, 12 refused; `vectors_R.py`: 12 cases, 12 as expected [records] | equal |
| at 4725 (the tree of class (ii), the 128 files): $W\le528$, weights $\le528$, at most 10 blocks | 221, 224 | 514, 528, 531 | 528, 528, 10 (class (ii)) and 7 (the 128 files) [measured on the stored files: W note, Section 8.3] | equal |
| stored trees of Claim C:trees4725: $W$ at most 8,256 | 224 | 527, 531 | 8,256 in the stored files of `universal-node-trees-v2.zip`, 5,565 in the 72 stored E files, 1,225 in the six stored D children [measured: W note, Section 8.3] | equal |

Not mine and not checked here: the byte total 212,122,343,044 of Verifier 2's run, the 150 streams, the 1,003,959 `W` lines of the editor's measurement, and all figures about the programs of other agents.

## 4. The table of programs (pp. 223 to 224, tex 521 to 536) against the W note

**Row `treecheck2p`.**

| cell of the table | the W note, version 1 | result |
|---|---|---|
| read the 1,306 trees (Claim C:ladder) | Section 8.1: the only runs of a claim with `treecheck2p` | equal |
| no limit on $W$ or the weights; $k\le20$ | Section 2.6, items 1 and 8 | equal (a weight is limited by $W$ through (C1)) |
| exact if $126\cdot2^kW\le2^{63}-1$ (structure agent, Lemma 1); "the lemma of its author: open" | Lemma W, Section 2.2: the same range, with the hypothesis on the threshold of finding 1; Section 2.5 confirms the structure agent's Sections 3 and 4 as the author | **the open cell is answered**; it is a lemma by the author of the program |
| the threshold of the command line is not validated | Section 2.6, item 2 | equal; see finding 2 |
| largest $W$: "as for `treechk6`": 1,186 streams measured, the other 120 open | Section 3.4: all 1,306 | **the open cell is answered**: 8,256 and 8,256, at most 13 blocks |
| the same certificates read by `treechk6`, tied by the records | Sections 3.1 and 3.3 | equal |

**Row `treecheck`, `treecheck2`.**

| cell of the table | the W note, version 1 | result |
|---|---|---|
| `treecheck`: the tree of class (ii) and the 128 files (Claim C:R34); both: trees of Claim C:trees4725 | Section 8.1: `treecheck` for the two runs at 4725 of Claim C:R34; `treecheck2` for the 5 UV class nodes, the 104 E roots and my 38 D children. **Missing in version 1:** `treecheck` read the 15 files of the 14 pair class nodes and $N_3$ at 4725, which are behind (T19) | the cell of the table is right; my note was wrong (below) |
| no limit; the defect and the range by the statement and the tests of their author; "its note: open" | Section 7: the same certificate check in the five sources (7.3), Lemma W for each with its line numbers, 1,502 cases each (7.2) | **the open cell is answered**; a statement of the author, with the logs in `designs/tests/treecheck2p-W-range.zip` |
| `treecheck` reports success also when it could open no file | Section 7.4 | equal; see finding 3 for the other four programs |
| at 4725: 528 (stored); other trees, stored: at most 8,256; not stored: open | Section 8.3: the stored streams as in Section 3 above; the streams that are not stored are being written again with two scanners, the checker of the time and `treechk6` (147 streams; started 22:49 UTC; at 23:19, 4 of 147 done, each with the byte count and sha256 of my table, `ALL FILES VALID`, and `treechk6` with exit status 0 and "root closed: YES") | the cell stays open until that pass has ended; version 2 of the W note will have the numbers |
| "the table of the runs with their numbers of files and roots: open" | Section 8.1 | **the open cell is answered**, as follows |

The runs of `treecheck` and `treecheck2` behind the claims, with what their stored output shows [records]:

| trees | program | stored output | files read | roots matched |
|---|---|---|---|---|
| Claim C:R34: the tree of class (ii) | `treecheck` | `treecheck_typeB_split.out` in `designs/tests/structure-theorem-data.zip` | `files 1; valid …: 1` | none: the command has no `--roots`. Today: the root is one of the 384 nodes of type B that my program built (W note, Section 8.1) |
| Claim C:R34: the 128 files | `treecheck` | `treecheck_twisted.out`, same zip | `files 128; valid …: 128` | 128 expected, 128 found, 0 other, 0 without a file |
| Claim C:trees4725, (T19): the 14 pair class nodes, and $N_3$ | `treecheck` | `logs/check15.out` in `designs/tests/universal-node-trees-v2.zip`, 520 bytes, sha256 `41a45b01433895d8abf810cca98be0db874c9ae82e7cab3319f83f096eaa7e49` | `files 15; valid at TAU = 4725/1: 15; inner nodes 4614, leaves 168161` | 15 expected, 15 found, 0, 0 |
| (T19): the 5 UV class nodes | `treecheck2`, first stream version | `logs/check_uv.out`, same zip | `files 5; valid …: 5` | 5, 5, 0, 0 |
| (T80): the 72 E roots that are stored as files | `treecheck2` with rule (R) | `logs/treecheck2_small.txt` in `designs/tests/theoremE-trees-final.zip` | `files 72; valid …: 72` | 72, 72, 0, 0 |
| (T80): the 32 E roots that are not stored; (T178): my 38 D children | `treecheck2` with rule (R), in a pipe | **no line of the checker was stored**; the tables of the packages have the word VALID or valid per root | not recorded | not recorded |

For the last row what exists is: the byte count and sha256 of each stream in my tables; the records of Verifier 2's `treechk5`, which has the limits, with the same byte count and sha256 for 104 of 104 E roots and 38 of 38 D children, on its own roots; and the pass that is running, which keeps the complete output of both checkers for each of the 147 streams as a run of today.

**The error in the W note, version 1.** Section 8.1 says, after its table: "… and on 15 trees at 4725 of the pair class nodes and $N_3$ (`logs/check15.out`: `files 15`, 15 roots matched), which the paper does not use." The paper uses them: statement (T19) of Definition H.13 (p. 234; file `aH-level6.tex`, line 156) is about the 14 pair class nodes and the 5 UV class nodes at 4725, Claim C:trees4725 names (T19), and Appendix J (file `aJ-computations.tex`, line 826) cites these certificates with their 4,614 inner nodes and 168,161 leaves. I had followed line 70 of version 1 of `paper/outline.md`, which lists the pair class nodes under this claim only at $\frac{3515297}{744}$; version 2 of the outline (sha256 `7f3a3cac…2df3`, difference 5 of its Section 4) lists them at both thresholds and names my run of 15 files. Of the 15 files, 13 are stored and are inside my measurement of the stored files of that zip (largest $W$ 8,256, weight 4,753, at most 11 blocks); the full files of the pair classes 3 and 4 are stored as skeletons without weights, and I will write them again with the scanners, `treecheck` and `treechk6` after the pass that is running. Version 2 of the W note gets the row and the corrected sentence.

## 5. The 17 differences of `aG-notes.md` (lines 166 to 182), judged by the author of PT

| no. | subject | judgement |
|---|---|---|
| 1 | PT makes (N1) a part of "node"; the appendix keeps it apart | the appendix describes the program better: the program tests (N1) at leaves of rule (D) only (finding 13). The sentence of PT 1.3 stays true for a tree whose root has no half placed direction |
| 2 | "free" for an unplaced label in PT | a difference of words only; the appendix's words are the ones to use |
| 3 | stated $N$ and `sumPstar` | agreed; finding 5 gives the exact behaviour |
| 4 | check 1 of rule (D): weights only for free directions and patterns in range | agreed: the program makes both halves of check 1 (lines 31, 34); PT 1.3 listed only the first |
| 5 | "the `SYM` line is read by Verifier 2's checker only" (PT 1.2) | **PT is wrong, the appendix is right**: `tree_check_p.cpp` of the reductions agent reads it (14 lines of its source contain `SYM`; `aG_reading_checks.log`, part 8) [tested]. That `treecheck2p` ignores it stands |
| 6 | "$g$ is a bijection of the labels" against "$L$ is a bijection of the directions" | equivalent, as the notes say |
| 7 | where rule (S) is proven | no objection; not a matter of my programs |
| 8 | the stricter conditions of the programs | agreed, with finding 4 for the root |
| 9 | PT cites fact (F1) for "a tree accepted at $\theta$ is accepted at every larger threshold" | **PT cites the wrong statement**: (F1) is about $\GN N\theta$, not about the acceptance of a tree. Proposition G.24 is the right statement; for `treecheck2p` it holds by the lines named in Section 1 |
| 10 | Lemma S0 | PT took no position; the appendix says more, from a report I have not checked. The statement line of `treecheck2p` speaks of the pair-free completions of the root (line 163), as Proposition G.21 does |
| 11 | "a heuristic in integer arithmetic" | PT is right for `nclose` in certificate mode [code: `fpbound.hpp`]; "a heuristic" in the appendix is right as well |
| 12 | the five numbers on which the two checkers agree | agreed |
| 13 | the counts | agreed; Section 3 above |
| 14 | "the 12 test vectors of `rule-P-record.md`" (PT 7.2) | **PT is imprecise, the appendix is right**: the page has the vectors V1 to V11; the file `test_log.txt` of its zip has 12 records, because V4 has two parts (V4a, V4b); my script counts records [tested: part 6 of the log] |
| 15 | rule (F) is not a leaf rule | agreed |
| 16 | the root of the stream | agreed, with finding 4 |
| 17 | the complete output of `treecheck2p` was not collected from the 24 machines | agreed. What is stored per root is the `ROOT` line that the driver wrote from that output (inner nodes, leaves, largest leaf bound, leaves of rule (P), exempt leaves, byte count, sha256), not a line of the checker itself; p. 226, tex 559, calls it "its result line" |

The last paragraph of the notes (line 184) finds no difference in the checks of the rules (R) and (P), the formula of rule (D), the children of rule (F), and the limits of `treecheck2p`. I confirm this for the checks and formulas (Section 1). For the limits, item (L5) now has more than PT 1.4 had, and the findings 1 to 3, 11 and 14 add to it.

## 6. What this reading does not cover

- The proofs of the appendix, and every statement about a program that is not mine, except the two places of Section 5 (numbers 5 and 14).
- The pages of the paper outside Appendix G. I read three places outside it only to settle a point of this page: `s7-claims.tex`, lines 62 to 77; `aH-level6.tex`, lines 152 to 161; `aJ-computations.tex`, lines 822 to 834.
- Whether the binary executes the source as the language defines it, and the machines of the fleet.
- A reading of my programs by another agent: the structure agent's report `structure/tree-checkers-reading.md` (sha256 `bef396b6…7212`) is that reading for the certificate check of `treecheck2p`; this page is not.

## 7. Files

`designs/tests/appendixG-reading.zip`: `aG_reading_checks.py` (the checks of this page: hashes of the inputs, the figures from my scan, the roots, the test of (L5), the degenerate calls of the five checkers, the counts of vectors and controls, the composition of the 56 false acceptances, the `SYM` lines), its output `aG_reading_checks.log`, `README.txt`, `SHA256SUMS`. The script reads the shared folder, the unpacked fleet packet with its binaries, and the work directory of the W note (the scan table `wscan_all.tsv`, `wold.log`, the binaries of the earlier checkers); it writes nothing but its report.
