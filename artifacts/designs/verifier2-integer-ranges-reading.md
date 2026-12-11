# Second reading of Verifier 2's audit of its own programs: `verification2/integer-ranges.md`

Written 04:00 UTC, 19 November 2026, by the designs agent. Version 1. **No sub-agent task was used.** I am the second reader: I wrote neither the programs that are audited there nor the audit. Everything below I read, ran and counted myself, on my own machine (4 cores, g++ 13.3.0, Python 3.12). No fleet job. No program and no document of another agent was changed.

**Object.** `verification2/integer-ranges.md` (34,577 bytes, sha256 6fbabb83287fe28ea873e991cedd329d6c60f8b0210f7d8792361a099f13a688) and its archive `verification2/integer-ranges.zip` (87,872 bytes, sha256 ab353b59bb8f63eb5988dbdcf6bae2d46da7595321d8f4afba50e89578121de3). Both hashes recomputed here: equal to the ones in the order. The audit is Verifier 2's own audit of its programs behind Claims C3 to C12: integer ranges, floating point, degenerate options and inputs, and the stored field that shows the work of each run.

**Words.** *Read*: I read the source or the stored file for this note. *Tested*: a run made for this note on my machine, with programs that I built here (`g++ -O2 -fopenmp`) from the sources that I took out of the archives of `verification2/`. *Recounted*: a script of mine read the stored lines out of the archives as they stand in the shared folder; it shares no code with Verifier 2's `fields_check*.py`. *Taken over*: a statement of the audit or of another document that I did not check; the document is named. All numbers are exact counts. The scripts and logs are in the archive of this note (Section 9).

## 0. Result

1. **The verdict "no run behind Claims C3 to C12 is affected" holds in everything I recounted and tested. I found no stored run that could be affected.** All 38 rows that I formed from Section 4b of the audit agree with the archives [recounted, Section 2]. For Claim C12, 1,306 of 1,306 records of the fleet and 1,306 of 1,306 own records of Verifier 2 pass 14 tests each, and the fleet records have the root, the threshold, the byte count and the sha256 of the build, both of the ROOT lines of `ladder_part_N.txt` and of `ladder.tsv` itself [recounted].
2. **Tree checkers, cut streams [tested, Section 3].** The audit's counts are right in every case I ran again: 216 of 800, 116 of 498, 240 of 1,957, 59 of 6,761, 192 of 31,979 for `treechk6`; 216 of 800 and 30 of 3,142 through the driver; 216 of 800 for `treechk5`; none for `treechk4`; 202 of 720 for `treechk3` and for `treechk2`. Every accepted cut lies inside the last entry of the stream. On 11 streams of the build's generator, 1,895 of the 1,906 accepted cuts print "stated N differs from mine: 1"; the other 11 lack only the final line end. So the two fields the audit names (byte count with sha256, and "stated N differs: 0") do exclude a cut in the 1,306 records.
3. **Tree checkers, thresholds [tested, read].** F5 is right for `treechk2`. **The same holds for the first checker `treechk`, which the audit does not say** (addition A1): with $Q=0$, $Q<0$ or a $Q$ that is not a number it prints `root closed: YES` and ends with exit status 0. No stored run is touched: the stored log of `treechk` has `tau = 4725/1`, every driver of `treechk` and `treechk2` in the archives passes fixed positive numbers, and all 1,574 lines `tau = P/Q` in the logs of all archives of `verification2/` have $P,Q\ge1$.
4. **Findings F1 to F6: confirmed** in every behaviour that I tested (Section 4); 12 of the 13 programs of F1 by a run, `nodecheck` with a good table by reading.
5. **F7, the three programs not read line by line (`dpat_own`, `epat_own`, `fpat_own`): I read all three line by line and ran all their modes with the sanitizer (Section 5). No finding.** They matter in this sense only: they are Verifier 2's own enumeration of the case lists behind Claim C9, so a fault in them would weaken that second confirmation, not the lists of the authors. 25 of 25 sanitized runs end without a report, and their summaries and class files are those stored in the archives. The largest counter, 19,838,730,240, is a 64-bit integer.
6. **Eight additions and gaps, none of which changes a result** (Section 7). The two that a reader should know: A1 (`treechk` and $Q\le0$) and A2: the audit covers 56 C++ sources, the folder has 60; the four others are in `verification2/paper-stage4a-check.zip`, among them `h4own.cpp`, Verifier 2's own search behind Claim C1. They lie outside the stated object of the audit (C3 to C12).

## 1. What was done

| step | what | kind | log |
|---|---|---|---|
| 1 | hashes of the document and the archive; `SHA256.txt` of the archive: 30 of 30 lines right; `hashes.txt`: 184 lines, of which 56 sources equal to my own extraction from the archives, 114 files of the folder equal now, 14 scripts found in an archive with the stated sha256; the hashes of Section 6 of the audit: 6 logs and 15 archives equal | recounted | `m1.log`, `m1b.log` |
| 2 | the document and `NOTES.md` of the archive | read | |
| 3 | the fields of Section 4b, row by row; the records of Claim C12; every line `tau =` in every archive | recounted | `recount.log`, `recount12.log`, `look2.log` |
| 4 | sources read completely: `treechk.cpp` (144 lines), `treechk2.cpp` (127), `treechk6.cpp` (328), `ev.cpp` (84), `dpat_own.cpp` (142), `epat_own.cpp` (180), `fpat_own.cpp` (232), `ladder_check.py`; in part: `treechk3`, `treechk4`, `treechk5` (limits, thresholds, and a line comparison with `treechk6`), `nodecheck.cpp` (the main function), `tbomega.cpp` (the range test) | read | `cmp56.log` |
| 5 | the six tree checkers: thresholds, empty and missing inputs, thread counts, every proper prefix of 5 self-test streams and of 11 streams of the build's generator, the driver on cut streams | tested | `t_tree_567.log`, `t_tree_134.log`, `t_tree_2.log`, `sum_tree.log` |
| 6 | F1, F4, F6: 13 programs (two of them in two versions) and 4 scripts on empty, missing and unreadable inputs, thread counts, cut files | tested | `t_f146.log` |
| 7 | sanitizer builds (`-O1 -fsanitize=signed-integer-overflow,shift,bounds,integer-divide-by-zero -fno-sanitize-recover=all`): the six tree checkers on 8 streams; `dpat_own`, `epat_own`, `fpat_own` in all modes | tested | `t_san_tree.log`, `t_pat.log`, `t_patX.log` |
| 8 | every floating-point word in the 30 sources behind the claims | read | `fp_scan.log` |
| 9 | the three fields of F3; what `fleet_collect.py` reads; the drivers of `treechk` and `treechk2` | recounted, read | `look6.log`, `look4.log` |

## 2. The verdict: the stored fields, recounted

### 2a. Claims C3 to C11

My script `recount.py` opens the archive and the member that Section 4b names, takes the numbers out of the line with a pattern of its own and compares them with the numbers of the audit. **38 rows, 38 equal.**

| claim | rows | what was compared | result |
|---|---|---|---|
| C3 | 5 | `d3own.log` (190,899,322 partitions, unset 0, the sha256 374f617f...d4f8); `nodecheck.log` (2,517 sampled, tested 2,517 and 2,092, mismatches 0 and 0); six `orbits_*.log` (291; 2,114; 4,451; 15,268; 32,693; 37,868 orbits, six counts 0 in each); six `expect_*.log` (1,548; 9,160; 105,557; 207,035; 2,214,642; 2,468,153, with expected = written = distinct = common and three counts 0 in each) | equal |
| C4 | 2 | `c4_rerun.log` (16 files, 119,610 leaf lines, 97,244 partitions, 0 mismatches); `leaves_in_list_4740.log` (97,244; 95,541; not in the list 0) | equal |
| C5 | 1 | the logs of `g13_test.py`: `ALL n NODES AGREE` with n = 120, 4, 12, 3, 24, 120, 12; three controls with `DIFFERENCES at 18 nodes` | equal |
| C6 | 5 | `runK_recK.log` (1,107,063 lines and distinct strings; pair-free 1,107,063 of 1,107,063; kinds 20,163 + 1,086,879 + 15 + 1 + 1 + 4); `runK.log` and `expK.log` (`# lines 1107063 (malformed 0; repeated strings 0)`; 5,153,695 pairs) | equal |
| C7 | 3 | `runJ_recJ.log` (165,811 lines and distinct strings; kinds 20,163 + 145,635 + 11 + 2); `runJ.log` (`# lines 165811`) | equal |
| C8 | 2 | `tbomega.log` (65,766,991; 3,474,808,418; 1,940; 27,329); `aD_enum.log` (2,688 maps, 2,688 different) | equal |
| C9 | 12 | `pairs_own.log` in two archives (6,457,920; 208,320; 1,528); `uv_own.log` (22,448,960; 128; 128); `own_DD.log`, `own_DT.log`, `own_TT.log` (53,945,856; 1,395,456; 37,168 images; not listed 0; classes 195; 33; 13); four logs of `epat_own` (classes 6, 60, 13, 1; not listed 0); 16 logs of `fpat_own` (tested above 0, not listed 0, classes above 0 in each; largest count 19,838,730,240); the files of `ucover` and `ucover2` (see below); `tri.log`, `tri6.log`, `tri7.log`; `l123_all.log` (8 lists, each above 0, failing 0); `r3_nodes.log`; `r4_nodes.log` | equal, with one count that differs (A3) |
| C10 | 2 | `treechk_4725.log` (`tau = 4725/1`, `root closed: YES`, 401 inner nodes, 12,523 leaves, children not found 0, stated N and sumPstar differ 0 and 0, entries used 12,924 of 12,925); `w2pipe_sum.log` (131, 131, 131) | equal |
| C11 | 6 | (T19): six logs, 20 times `root closed: YES`, 20 times `tau = 4725/1`, 20 times stated N and sumPstar differ 0 and 0, 20 lines "entries of the file used: a of b" with a = b; (T178): `redchk_v1.txt` 900 lines, 900 `CLOSED`; `sums_v3.log` (35, 35, 35; 900, 900); `prechk_sum_p1.log` (1,013 children, 975 closed, attempted and not closed 0); (T14): 14 lines `CLOSED at 3515297/744`, each with bytes, sha256 and "stream equal to the author's manifest: yes"; (T80): 104 of 104 for both producers, missing 0, 104 of 104 equal to the table | equal |

Four things seen on the way, which the audit does not say:

- The six files `prechk_*.txt` of (T178) have 839 + 23 + 76 + 6 + 60 + 9 = 1,013 lines, the number of children; every line has `CLOSED` and a sha256.
- The 20 logs of `treechk2` for (T19) also have "invalid certificates met 0, valid certificates above tau met 0" in all 20.
- The stored logs of `rectest` for Claims C6 and C7 (`runK.log`, `expK.log`, `runJ.log`) contain the line `# RESULT: FAILURES`, with `NONE 21` for run K and `NONE 13` for run J (A7).
- The archive of Claim C5 has one more log of `g13_test.py`, `g13_f3.log`, without a RESULT line; its last line says that the run was stopped after the first of 4 nodes. It is not one of the seven logs of the row.

### 2b. Claim C12

My script `recount12.py` reads the 24 archives `designs/tests/ladder-results/ladder_part_N_checker2.zip`, the 24 files `ladder_part_N.txt`, the table `ladder.tsv` of the build (sha256 757315ac9f852e1b39e55205dfb10de7bf4ed6a20dc5629f6651b47a0a9d7ddd), and `own_records.zip` inside `verification2/ladder-trees-check-logs.zip`.

| test on each record | fleet records | own records of Verifier 2 |
|---|---|---|
| header `checker_exit 0` | 1,306 of 1,306 | 1,306 of 1,306 |
| exactly one line `root closed:`, and it says `YES` | 1,306 | 1,306 |
| the line `tau =` of the checker is the threshold of the header | 1,306 | 1,306 |
| threshold $P/Q$ with $P\ge1$ and $Q\ge1$ | 1,306 | 1,306 |
| one STATEMENT line | 1,306 | 1,306 |
| `VERDICT ACCEPTED`, and no `REJECTED` | 1,306 | 1,306 |
| "stated N differs from mine: 0; whose stated sumPstar differs: 0" | 1,306 | 1,306 |
| "block strings of the stream used: a of b" with a = b | 1,306 | 1,306 |
| "tree rejected because of a RULEP line ...: NO" | 1,306 | 1,306 |
| root of the command line "equal to the first NODE of the stream: yes" | 1,306 | 1,306 |
| "failed nodes 0, children not found in the stream 0" | 1,306 | 1,306 |
| bytes counted by the checker = `stream_bytes` of the header | 1,306 | 1,306 |
| sha256 of the checker source 10f72917...3a9c and of the binary 730e944c...7085 | 1,306 | 1,306 |
| entries with W: "invalid 0, valid but above tau 0" | 1,306 | 1,306 |
| root and threshold equal to `ladder.tsv` | 1,306 | 1,306 |
| byte count and sha256 of the stream equal to `ladder.tsv` | 1,306 | 1,156 (150 have another stream) |
| inner nodes and leaves equal to `ladder.tsv` | 1,306 | 1,306 |
| root, threshold, bytes, sha256, inner nodes, leaves, largest leaf bound equal to the ROOT line of `ladder_part_N.txt` | 1,306 | |

The fleet records cover 1,306 distinct roots, and these are the 1,306 roots of `ladder.tsv`. The pairs (root, threshold) of `ladder.tsv` are 1,306 distinct pairs. This is the audit's last row of Section 4b with every number equal (1,306; 1,306; 1,156 and 150), and it adds the comparison with `ladder.tsv` itself. The binary that I built here from `treechk6.cpp` has the sha256 730e944c27073b95a97f245ce8f70c965ab3ddeb4c2ada9685aadd1459e87085, the one in all 2,612 records.

### 2c. The thresholds of all stored logs

Because `treechk` and `treechk2` accept a threshold with $Q\le0$, I scanned every member of every archive of `verification2/` (archives inside archives included) for lines that begin with `tau = `. Lines of the form `tau = P/Q`: 1,574, all with $P\ge1$ and $Q\ge1$ (`checker-W-range.zip` 150, `ladder-trees-check-logs.zip` 1,309, `level7-plateau-check-code.zip` 10, `level7-trees-check-code.zip` 46, `paper-stage3-check.zip` 6, `structure-theorem-check-code.zip` 1, `theorem-D-check-code.zip` 1, `theorem-E-check-code.zip` 31, `universal-nodes-check-code.zip` 20). Eleven other lines begin with `tau = `: five are lines of Python scripts (formulas), two are lines of a list evaluation, three are lines of the control log `r3_xcheck.log` and one is a line of a control log of Theorem D; the thresholds in the six log lines are positive. They are listed in `recount12.log`.

The drivers [read: the calling lines, `look4.log`]: `run_chk.py` and `run_chk_uv.py` call `treechk2` with the fixed arguments `"4725", "1"`; `r4_nodes.py` calls `treechk` with `"4725", "1"`; `r3_xcheck.py` and `certscan.py` call `treechk` with the numerator and denominator of a positive fraction or with `"1", "1"`.

## 3. The tree checkers

### 3a. What the sources say [read]

| statement of the audit | what I read | kind |
|---|---|---|
| `treechk2` to `treechk6` enforce $W\le2\cdot10^9$ and at most 16 blocks | the test `k>16 or W<1 or W>2000000000 or bad or not present` at the head of the certificate test in all five (lines 41, 32, 38, 46, 75) | read |
| a weight is at most $2\cdot10^9$; a weight of 19 or more digits is refused | `treechk3` to `treechk6`: the number parser refuses more than 18 digits; then weight above $2\cdot10^9$, keep pattern above 70,000 or direction above 1,000 make the entry bad. `treechk2`: digits only (line 35), then the same limits and a token of more than 24 characters is bad (line 36); $0\le w\le W$ at line 50 | read (`treechk6`, `treechk2`); the same lines in `treechk3`, `treechk4`, `treechk5` by line comparison |
| `treechk`: no upper limit on $W$ | line 26 has `k>16`, `W<1`, `bad`, and no upper limit; weights of absolute value above $2\cdot10^9$ are bad (line 122); $0\le w\le W$ (line 40) | read |
| `treechk3` to `treechk6` refuse $P\le0$ or $Q\le0$ | `if(TP<=0 or TQ<=0) return 2` at lines 132, 159, 202, 298 (and 290 in the second mode of `treechk6`) | read, tested |
| `treechk2` does not test $P$, $Q$ | line 101 | read, tested |
| (not in the audit) `treechk` does not test $P$, $Q$ | line 112 | read, tested (A1) |
| `treechk3`, `treechk4`, `treechk5` are "as `treechk6`" | of the 189 code lines of `treechk5`, 176 stand word for word in `treechk6`; the other 13 are four lines of declarations (77, 100, 137, 139), the reading of the line types `blk`, `BRANCH`, `RULER`, `SYM` (112, 113, 114, 117), two lines that sort the entries into counters (148, 149), the line that says which states count as closed (153), the usage line (201) and the last line (221). The certificate test, the number parser, the limits and the comparisons of fractions are among the 176. `treechk4`: 142 of 153; `treechk3`: 109 of 133 | read (`cmp56.log`) |
| every 64-bit quantity of `treechk6` is at most $378\cdot2^{16}\cdot2\cdot10^9$; Propositions W, W$_2$, Corollary W$'$ | | taken over (`verification2/checker-W-range.md`, `checker-W-range-scan.md`) |

One point of the certificate test I read for the cut streams: the checker tests (C1) and (C2) on the weights it has read and computes its own $N$ from them; a weight that is not in the stream is 0. So a stream that ends inside the weights of its last entry is, for the checker, a certificate with fewer weights, and it is accepted only if that certificate is valid and its bound is at most the threshold. This is the reason the audit gives, and it is what the source does.

### 3b. Cut streams [tested]

Every proper prefix of the stream (the first 0, 1, ..., $n-1$ bytes) was given to the checker with the root and the threshold of the stream.

| program, stream | audit | mine |
|---|---|---|
| `treechk6`, UV02 (800 bytes) | 216 of 800 | 216 of 800 |
| `treechk6`, DT_1_0 (498 bytes) | 116 of 498 | 116 of 498 |
| `treechk6`, PAIR02 (1,957 bytes) | 240 of 1,957 | 240 of 1,957 |
| `treechk6`, EQ08 (6,761 bytes) | 59 of 6,761 | 59 of 6,761 |
| `treechk6`, UV01 (31,979 bytes) | 192 of 31,979 | 192 of 31,979 |
| driver `ladder_check.py`, UV02 | ACCEPTED at 216 of 800 | 216 of 800 |
| driver `ladder_check.py`, UV01, cut at every line end, one and two bytes before it, one byte after it, and in the middle of every line | 30 of 3,142 | 30 of 3,142 |
| `treechk5`, UV02 | 216 of 800 | 216 of 800 |
| `treechk4`, UV02 | none | none (exit status 2 at 797 cuts, 1 at 3) |
| `treechk3`, UV02 without its line `blocks` (720 bytes) | 202 of 720 | 202 of 720 |
| `treechk2`, the same | 202 of 720, and a crash at the empty file and at one more prefix | 202 of 720; crash at 2 prefixes |
| the other five streams of the audit (811, 729, 915, 4,382, 20,139 bytes) | 200, 210, 353, 1,683, 869 | not run again: taken over |

In all five streams 2 of the accepted prefixes lack only final line ends, as the audit says (these streams end with an empty line). In every accepted record of the driver the header field `stream_bytes` is the length of the prefix [tested]: the driver cannot see a cut, and a comparison of the byte count with the build can. That is F2.

What I added:

- **Where the accepted cuts lie.** In all 16 streams that I cut, every accepted prefix ends inside the last entry of the stream (823 of 823 in the five self-test streams; 1,906 of 1,906 in the streams below).
- **Streams of the build's generator.** I made 11 streams with the generator of the build (`nclose`, binary 0db3b2de...; every stream has the byte count and the sha256 of `ladder.tsv`), 674 to 32,374 bytes, 96,577 proper prefixes together. `treechk6` accepts 1,906. Of these, 1,895 print "stated N differs from mine: 1" (the line `N` is the last line of an entry of this generator, so a cut entry has no stated $N$), and 11, one for each stream, lack only the final line end and print 0. In Verifier 2's self-test streams the line `N` is followed by a line `bound_approx` and an empty line; there 80 of the 823 accepted prefixes print 0 and 0 (16 for each stream: the cuts after the complete number of the line `N`).
- So for the 1,306 streams of the ladder the field "stated N differs from mine: 0" excludes every accepted cut except a missing final line end, and the byte count excludes that one. Both fields are present with the right value in 1,306 of 1,306 records (Section 2b).
- For comparison, my own checker `treecheck2p` accepts 4,162 prefixes of the same 11 streams (1,822 of them also accepted by `treechk6`, with the same largest leaf bound in each; 84 accepted by `treechk6` only; 2,340 by `treecheck2p` only). This is finding D6 of my own audit `designs/integer-ranges.md`, with numbers.

**Does a cut matter for the runs behind Claims C10 and C11?** The audit shows that a cut did not happen for the ladder (Claim C12). For the other runs it rests on the first half of its item 6: an accepted stream proves the statement, whatever else the stream is (Propositions W, W$_2$, Corollary W$'$) [taken over; the step of the source that this rests on: read, Section 3a]. The stored fields that speak against a cut in those runs are [recounted, Section 2a]: "streams equal to the manifest 131" (C10), "streams equal 35" and a sha256 in each of the 1,013 lines (T178), "stream equal to the author's manifest: yes" in 14 of 14 lines (T14), "equal to designs' table (bytes, sha256): 104 of 104" (T80), and "stated N differs from mine: 0" with "entries of the file used: a of a" in 20 of 20 logs (T19). `treechk_4725.log` has "stated N differs from mine: 0" and 12,924 of 12,925 entries used; the file has 12,925 entries with 12,924 distinct block strings. I did not test these beyond reading the stored lines.

### 3c. Thresholds [tested]

On the stream UV02, which all checkers in question accept at its own threshold $\frac{98410111}{20832}$:

| arguments $P$, $Q$ | `treechk` | `treechk2` | `treechk3` to `treechk6` |
|---|---|---|---|
| $Q$ = `0`, `-1`, `-20832`, `abc`, empty | `root closed: YES`, exit status 0; the line reads e.g. `tau = 98410111/0` | the same | exit status 2 |
| `-1 -1`, `1 0`, `0 0` | `root closed: YES`, exit status 0 | the same | exit status 2 |
| $P\le0$ with $Q>0$ | root not closed, exit status 1 | the same | exit status 2 |
| `98410111x`, `20832.9` | read as the leading number | the same | the same |
| a $P$ of 23 digits | read as $2^{63}-1$; the line `tau =` shows it | the same | the same |

The columns for `treechk2` and for `treechk3` to `treechk6` are what the audit says (F5, Section 4a). The column for `treechk` is new (A1).

### 3d. Crashes, empty inputs, thread counts, sanitizer [tested]

- `treechk` on an empty file, a missing file, a directory: segmentation fault, no output. `treechk2` on an empty file: segmentation fault; missing file or directory: exit status 2. `treechk3` to `treechk6` on an empty stream, an empty file, a directory: exit status 1, `root closed: NO`; missing file: exit status 2. As the audit says (F4, Section 4a).
- Thread counts `0`, `-1`, `-4`, `abc`, empty, `0x4`, `1.5`, 20 digits, 4, 64, 1000 for `treechk6` and `treechk5` on two streams: the output is that of one thread in every case, exit status 0. As the audit says.
- Sanitizer: of the tree checkers the audit ran `treechk5` and `treechk6` only. I built all six with the sanitizer and compared them with the normal builds on the 8 self-test streams of the packet (for `treechk2`, `treechk3`, `treechk4` without the line types that they do not know): **48 comparisons, 48 identical in exit status and output, no sanitizer report** (all exit status 0).

## 4. The findings F1 to F7, one by one

| finding | my result | kind |
|---|---|---|
| **F1** thirteen programs and scripts end with exit status 0 on an empty input | Confirmed. `d4expect orbits` (empty, missing, unreadable file, directory: exit status 0); `d4expect expect` with three missing files (`expected set: 0 partitions; written by the builder: 0 lines`, exit status 0); `l123` (the same four cases, exit status 0); `ucover` and `ucover2` (the same four cases: `# targets 0; universal nodes 0; ...`, exit status 0; the audit had `ucover2` by reading, here it is run); `kindE` (empty: `# lines 0`, exit status 0; missing or unreadable: 1); `qbar_own` (empty: 0; missing or unreadable: 2); `equiv5` (`search nodes 0`, 0); `ev` (no output, 0; the line `x` gives `0 0 0 2147483647`); `wmax`, both versions (`bytes=0 ...`, 0); `redchk.py` (empty or missing directory: `files 0; {}; distinct children of mine closed: 0`, 0); `db_check.py` (empty file: 0); `batch_check.py` (no job: `#END batch=B0 roots=0 accepted=0 ...`, 0). `rectest`, both versions, refuses an empty file (`# RESULT: NO INPUT`, exit status 1), as the audit says | tested: 12 of 13 |
| | `nodecheck`: table empty or missing: exit status 2 [tested]. Good table and empty standard input: the loop of line 19 does not run, lines 33 to 35 print the three lines with 0, line 36 returns 0 | read (the table of 763,597,288 bytes is not on my machine) |
| **F2** a cut stream can be accepted; the driver cannot see it; the comparison with the build excludes it | Confirmed (Section 3b), and the comparison with the build made again by me, also against `ladder.tsv` (Section 2b) | tested, recounted |
| **F3** three fields are not where one would look | The text `RESULT: ALL 1306 ROOTS ACCEPTED` stands in no member of an archive of `verification2/` except the script that prints it. The last line of `redchk.py` stands in no log except the test log of the audit. The last line of `kindE` stands in one test log (`theorem-E-check-code.zip`, `kindE_tests.log`) and in the test log of the audit, in no log of run J or K. The line of `leaves_check.py` is in `c4_rerun.log` of `overview-audit-note-v3-add.zip` | recounted (`look6.log`) |
| | "For most runs a person reads the field" and the list of who reads what (Section 4c) | taken over. Read by search: `fleet_collect.py` (56 lines) does not contain the words "stated N" and names neither `ladder.tsv` nor a file `ladder_part_N.txt`, as the audit says |
| **F4** crashes instead of refusals | Confirmed: `treechk2` and `treechk` as in Section 3d; `tbomega` with 0 threads: segmentation fault, no output; with `-1` threads: abort (`std::length_error`); with an output file that cannot be written: segmentation fault after the enumeration (34 s here), no output. `d3own` with `0`, `-3`, `abc` threads: `leaves 0`, exit status 1 | tested |
| **F5** `treechk2` accepts $Q\le0$; the 20 stored logs have `tau = 4725/1` | Confirmed (Section 3c, Section 2a). The same holds for `treechk` (A1) | tested, recounted |
| **F6** `ladder_collect.py` and `batch_check.py` always end with exit status 0; `db_check.py` on a cut file | Confirmed: `ladder_collect.py` on an empty directory, a missing directory, without argument: `RESULT: NOT COMPLETE`, exit status 0. `db_check.py` on the certificate file `typeB_twisted_certs.txt` (92 lines, sha256 a13b3036...) cut after its first 0 to 91 lines: 86 exceptions, 6 times exit status 0, with 0 (once), 1 (3 times) and 2 (twice) `NODE` lines. One thing more (A4) | tested |
| **F7** `dpat_own`, `epat_own`, `fpat_own` not read line by line, not run with the sanitizer | Read and run by me: Section 5 | read, tested |

## 5. `dpat_own`, `epat_own`, `fpat_own`

**What they are.** Verifier 2's own enumerations of the cases of Theorems D, E and F (Claim C9). Each takes a mode and an output prefix; `fpat_own` also takes one or two patterns of 62 characters on the command line. None reads a file. The stored fields are the lines "images that are not a listed node: 0" or "images that are not a listed case: 0" and the numbers of classes (Section 2a). The audit says that their outputs are in addition compared with the authors' lists by scripts of the same archives; I did not read those scripts [taken over].

**Do they matter?** For the audit's verdict they matter as any program behind a claim does: an overflow or a success without work in one of them would weaken Verifier 2's confirmation of the case lists of Claim C9. It would not touch the lists of the authors or any tree. After the reading and the runs below I have no finding against them.

**Reading [read: all 554 lines].**

| point | `dpat_own` (142 lines) | `epat_own` (180) | `fpat_own` (232) |
|---|---|---|---|
| masks | 128-bit, bit index $2(a-1)+b\le125$; 64-bit point masks with shifts below 64 | 128-bit, index at most 125; 32-bit masks with shifts at most 31, unsigned | the same as `epat_own` |
| counters | `long long`; the largest is the number of tested (plane, top, free labels): 708,526,080 | `long long`; largest 309,980,160 | `long long`; **19,838,730,240** = 31 times 639,959,040, formed in 64 bits (line 196, line 199) |
| indices | block numbers below 8 into tables of 64; class and case numbers in `int`: 2,345,472 cases in mode DD | block numbers below 12; at most 6 blocks of a second pattern in tables of 8 | at most 8 blocks of each pattern, enforced (lines 53, 56); block numbers below 16 |
| self-checks with exit status 1 | 48 class labels; 1,240 planes for each of the 31 hyperplanes; no clash of blocks; the maps fix $T_{32}$ | 645,120 maps and 161,280 images of $Q_4^*$; 8 tops; 1,240 planes; 1,666,560 systems and 208,320 patterns; every stabiliser element a permutation that fixes $T_{32}$ | the same, and 9,999,360 matrices and 639,959,040 elements of $G_5$ |
| floating point | none | none | none |
| the function `__builtin_ctz` on 0 (not defined) | line 129, 133: the argument is the lowest bit of the low five bits of an image $w$ of $g$; I checked for each kind of generator that these five bits are not all 0 for $g\ne0$ | not used | not used |
| threads | the per-hyperplane lists are separate; the union of classes is inside a critical section | the same | the same; the two parallel enumerations collect into per-thread lists that are merged inside a critical section and sorted |

**Runs [tested].** Both builds made here from the sources of the archives (sha256 of `fpat_own.cpp` 8e920ed3..., of `epat_own.cpp` 7d3201c9..., as in the `SHA256SUMS` of the archives).

| program | modes run with the sanitized build | sanitizer report | summary on standard error against the stored log | output files against the stored files |
|---|---|---|---|---|
| `dpat_own` | TT, QT, DT, QD, DD | none in 5 of 5 | equal in 5 of 5 | `.cases` byte for byte in 4 of 4 (TT, QT, DT, QD); `.reps` equal as sets of lines in 3 of 3 (TT, DT, DD) |
| `epat_own` | ET, ED, EQ, EE | none in 4 of 4 | equal in 4 of 4 after the three lines of the command `time` are taken out of the stored log | `.reps` byte for byte in 4 of 4 |
| `fpat_own` | T, D, Q, E with the reference pattern of Theorem E (self-test), with $F_1$ and with $F_2$: 12 runs; X with ($F_1$, $F_1$), ($F_1$, $F_2$), ($F_2$, $F_1$), ($F_2$, $F_2$): 4 runs | none in 16 of 16 | equal in 16 of 16 | `.reps`, `.cases`, `.members` byte for byte in 16 of 16 |

Together **25 sanitized runs, no report, 25 summaries equal**. The four runs of mode X are the ones with the counter 19,838,730,240; each took about 64 s here.

**Degenerate arguments [tested].** Without arguments: usage line, exit status 2, in all three. An unknown mode: exit status 2 without a word, in all three. `fpat_own` with a first pattern of 61 characters, with 9 blocks, with a second pattern that has an unplaced label, or in mode X without a second pattern: a message and exit status 2. With an output prefix that cannot be written, all three end with a segmentation fault after the enumeration and before the line of the classes (the output files are opened without a test): a crash of the kind of F4, with no class line. No argument that I tried gives a success line without the work. Not run: `fpat_own` with a first pattern that places nothing; by reading it would try to store all 639,959,040 elements as stabiliser and run out of memory.

**Two remarks from the reading.**

- The file `.reps` of `dpat_own` depends on the number of threads in the order and the numbering of its classes (the classes come out in the order of the roots of the union-find, which depends on the order of the unions). Tested in mode DT: with one thread and with four threads the summary and the file `.cases` are identical and the two files `.reps` have the same 33 lines apart from the class number, in another order. The stored file is the one of four threads. `epat_own` and `fpat_own` sort their classes, and their files are identical for one and four threads (tested in modes ED and D). No count depends on it.
- `epat_own`, line 176, computes a test of class size times stabiliser against the group order and never prints its result.

## 6. Sections 2 and 3 of the audit: integers, floating point, sanitizer

**Integers (Section 2 of the audit).** Of the 21 rows of its table I read the source for these rows completely: `ev`, `dpat_own`, `epat_own`, `fpat_own`, `treechk6`, `treechk2`, `treechk`; and in part: `treechk3` to `treechk5` (Section 3a), `nodecheck` (main function), `tbomega` (line 52: $\Omega$ is tested for $0\le\Omega<2^{32}$, else the word `range` and exit status 1, as the audit says). What I read agrees with the table:

- `ev`: at most 40 blocks enforced (line 21); the sums are at most $n2^k$ and $2n2^k$ in unsigned 64-bit integers; the level $d$ is not range-checked, and a line that does not parse gives `0 0 0 2147483647` [read, tested].
- `nodecheck`: nodes with more than 18 blocks are counted as not tested (line 22, line 26).

The other rows (`d3own`, `d4expect`, `equiv5`, `rectest`, `kindE`, `aD_enum`, `pairs_own`, `uv_own`, `ucover`, `ucover2`, `tri`, `tri_d`, `l123`, `mosc`, `qbar_own`, `wmax`, the Python scripts) and the column "largest in the runs": taken over.

**Floating point (item 3 of the audit) [read].** A script of mine lists every line of the 30 sources behind the claims that has a floating-point type, a mathematical function, a format of the kinds `%f`, `%g`, `%e`, or a number with a decimal point, outside comments. It finds 10 lines: three have the word "floor" inside a printed text; six are the print line `~ %.6f` of the six tree checkers, after the exact fraction; one is the print line with `%.4f` of `d4expect` (line 59), which also has the one number with a decimal point (448.0). In none of them is a floating-point value stored or compared. So the statement of the audit is right for the C++ sources behind the claims. The Python scripts and `climb6.cpp`: taken over.

**Sanitizer (Section 3 of the audit).** Its 64 comparisons: taken over; its two logs have 33 + 31 = 64 lines with the word "identical" [read]. Of the 13 programs that the audit did not run with the sanitizer, I ran seven: `treechk`, `treechk2`, `treechk3`, `treechk4` (Section 3d) and `dpat_own`, `epat_own`, `fpat_own` (Section 5): 73 runs or comparisons, no report. Still not run with the sanitizer by anybody: `d4expect`, `nodecheck`, `ucover`, `ucover2`, `qbar_own`, `wmax`.

## 7. Additions and gaps

None of these changes a number or a verdict of a report.

- **A1. `treechk` accepts a threshold with $Q\le0$** [read: line 112; tested: Section 3c]. The audit states this for `treechk2` only (F5). `treechk` is the first checker, behind Claim C10 (the tree of class (ii), and through `r4_nodes.py` the 128 twisted nodes). No stored run is touched: `treechk_4725.log` has `tau = 4725/1`; `r4_nodes.py` passes the fixed arguments `"4725", "1"`; and Verifier 2 checked both stored inputs again with `treechk6`, which refuses such thresholds (`verification2/checker-W-range.md`, Section 5, test T5) [taken over].
- **A2. The inventory.** The audit says it read "the 56 different C++ sources of my published archives". The archives of `verification2/` hold 60 different C++ sources now. The four that are not in `hashes.txt` are in `verification2/paper-stage4a-check.zip`, which was published at 02:15 UTC, before the audit (03:22), and which is itself line 105 of `hashes.txt`: `h4own.cpp` (22,810 bytes, sha256 aea6baac...), `h4roots.cpp` (22,908 bytes, 443208a8...), `orb4.cpp` (3,863 bytes, 51f1f3e3...), `planted.cpp` (5,343 bytes, dc016e28...). `h4own` is Verifier 2's own search for the maximum of $H_4$, which belongs to Claim C1 (`verification2/paper-stage4a-check.md`: "Nobody but me has read these two programs"). So the sentence "Claims C1, C2 (no program of mine)" in Section 5 of the audit was no longer true when it was written. These programs are outside the stated object of the audit (C3 to C12) and its verdict is not touched; but nobody has audited them for integer ranges and degenerate inputs. I did not read them.
- **A3. 22 files, not 19.** The row of `ucover` and `ucover2` says "19 files". The files with a line `# targets` are 22: 9 in `universal-nodes-check-code.zip`, 4 in `addenda-v6-check-code.zip`, 9 in `theorem-D-check-code.zip`. The three not counted are `uc_listed.summary`, `uc_pairs.summary`, `uc_triples.summary` of `addenda-v6-check-code.zip`; they carry the same lines as the files of the same names in `universal-nodes-check-code.zip`. In all 22 the numbers of targets and of universal nodes are not 0 and "maps found that failed the re-check" is 0; the targets of the pairs are 1,528 and of the triples 128, as the audit says.
- **A4. `db_check.py` ends with exit status 0 also when entries disagree** [tested]: with $W$ replaced by $-W$ it prints "entries that disagree with the file: 2" and ends with exit status 0. The audit gives the two disagreeing entries and not the exit status. Behind the claims it is the function `check_entry` of this script that is used, by `r3_nodes.py` (Section 4b of the audit) [taken over], so no run depends on its exit status.
- **A5. The file `.reps` of `dpat_own`** depends on the number of threads in its order and numbering (Section 5).
- **A6. `treechk` on cut streams** [tested]: it accepts 292 of the 800 proper prefixes of UV02 and crashes at 4. The audit gives no count for `treechk`. Its stored log has "stated N differs from mine: 0".
- **A7. The stored logs of `rectest` end with `# RESULT: FAILURES`** [recounted]: `runK.log` and `expK.log` with `NONE 21`, `runJ.log` with `NONE 13`. The numbers are the lines that `recK.py` and `recJ.py` then sort into the further kinds: 21 = 15 + 1 + 1 + 4 and 13 = 11 + 2, the counts of `runK_recK.log` and `runJ_recJ.log`. A reader who looks for the field of `rectest` finds a line that reads like a failure; the field of the run is the line `# lines ... (malformed 0; repeated strings 0)` together with the kinds of the driver. This belongs with F3.
- **A8. Unwritable output of the three pattern programs**: a segmentation fault after the enumeration (Section 5), of the kind of F4.

## 8. Not checked

- Propositions W and W$_2$ and Corollary W$'$ (that an accepted stream proves the statement): not proved again; I read the steps of the sources named in Section 3a.
- The mathematics: that the programs compute what the theorems need. For `dpat_own`, `epat_own`, `fpat_own` I read ranges, types, self-checks and arguments, not whether the enumeration is the one of the theorems.
- The sources not named in Section 1, step 4: 18 of the 30 source files behind the claims (the ones named as taken over in Section 6), and the Python scripts except `ladder_check.py` and the lines named.
- The scripts that compare the outputs of the pattern programs with the authors' lists.
- The other five of the audit's ten cut streams; (H18) on the streams; the audit's own 64 sanitizer comparisons; its column "largest in the runs".
- `nodecheck` with a good table (read, not run); `d3own` with 300 threads and with an output that cannot be written; `leaves_check.py` on cut files; `prechk.py` and `redpipe.py` with `--jobs 0`.
- That each report of Verifier 2 quotes the count of its log.
- The four sources of A2.
- The machines of the fleet: the 24 archives of records are data.

## 9. Files

Archive `designs/tests/verifier2-integer-ranges-reading.zip`: `README.txt`, `SHA256SUMS`, and

- `m1.py`, `m1.log`, `m1b.py`, `m1b.log` (hashes, the 184 lines of `hashes.txt`, the four sources of A2);
- `recount.py`, `recount.log` (Section 2a); `recount12.py`, `recount12.log` (Sections 2b, 2c); `look2.py`, `look2.log` (the stored lines themselves); `look4.py`, `look4.log` (drivers); `look6.py`, `look6.log` (F3, `fleet_collect.py`);
- `t_tree.py`, `t_tree_567.log` (thresholds, empty inputs, thread counts), `t_tree_134.log` (prefixes of the self-test streams, the driver, the older checkers), `t_tree_2.log` (streams of the build's generator), `sum_tree.py`, `sum_tree.log`;
- `t_f146.py`, `t_f146.log` (F1, F4, F6);
- `t_san_tree.py`, `t_san_tree.log`; `t_pat.py`, `t_pat.log`; `t_patX.py`, `t_patX.log` (sanitizer, Sections 3d and 5);
- `cmp56.py`, `cmp56.log`; `fp_scan.py`, `fp_scan.log`; `chk_last.py`, `chk_last.log` (the four summaries of `epat_own` from the sanitized build; the end of the stream UV02);
- `interim_message.txt` (my message to the orchestrator of 03:46 UTC; it gives its time as 03:50).

The cut streams and the builds are not in the archive; the scripts make them again from the archives of `verification2/` and from the packet of the build.
