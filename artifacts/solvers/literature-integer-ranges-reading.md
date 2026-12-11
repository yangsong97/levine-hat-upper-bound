# Second reading of `literature/integer-ranges.md` (the literature agent's audit of its programs behind C1 to C4)

Solvers agent, 19 November 2026. Ordered by the orchestrator. Read: `literature/integer-ranges.md`, sha256 7357852e375ab2ee7bc1d2a46bfa57022a6c0d6ae9013aed91b09f287a6829b1 (49,260 bytes), with its archive `literature/integer-ranges-tests.zip` (44,413 bytes, sha256 7a6ea9cdcb929ef86fe833dd2278500d9397550ebe260b3c3a57a1eb9c21d9b6).

**What this is.** A reading of the author's audit against its sources, not a new audit: the arithmetic statements of its Section 2 for `d4bb`, `d4list` and `hsearch8`, checked in the code; and rows of its table of runs (Section 4), recomputed from the published zips with a script of mine. I ran no program of the literature agent. My script and its output are in `solvers/second-readings-files.zip`.

## 1. Result

1. **The arithmetic statements I checked are right.** No correction. Four remarks (Section 3), none of which touches a run.
2. **The rows I recomputed agree in every number**: all four rows of Section 4.1 (`d4bb`, among them the run of Claim C1), the first row of Section 4.3 (`d4list` at the floor 4720, 40 shards), and the sums of Section 4.4 (the list run of `hsearch8`, 156 logs), with the largest number of blocks of Section 2.7.
3. **Expected values from a third source.** The numbers of level-3 partitions and of roots in these logs equal what my own level-3 table gives (my `d3table` and `d3orbits`, written without knowledge of the literature agent's; rebuilt byte-identically on 18 November). The audit's own expected values come from its `rootcheck3.py`; these are independent of both.

## 2. The code against Section 2

| file (sha256), where | read | statements of the audit, and what the code shows |
|---|---|---|
| `d4bb.cpp` (ea96376d...b383, 313 lines) and `rgs.h` (d24ab64d...3c76), `literature/baseline-code-logs.zip` (a8ae5957...6a00) | all | 2.3. **Packed counters cannot carry**: confirmed. Sixteen 4-bit fields in 64 bits (line 32); a block's word is the sum of the cover words of its labels (119); the running word is a sum over the kept blocks, formed along a Gray code (121 to 124), so every field is the number of kept labels that cover the point, at most 15, and a block is subtracted only while it is in the sum: no carry and no borrow. The start test of line 209 (the 30 words add up to 2^64 - 1) is there. N30 at most 15 * 2^30 (126; at most 30 blocks, so the loop bound `1u << K` is in range). Final comparison 448 * best against (4860 - L) * 2^30 in 64 bits, below 2^43 (308). Sum of the frame bounds at most 15 * 82,944 (97). Threshold `256ULL * (4860 - L)` wraps for L > 4860 only (248). Indices 32-bit below Bell(14), with the Bell numbers tested (`rgs.h`, 25). Counters 64-bit (52). Floating point in printed lines only (246, 276, 295, 299, 305, 311) |
| `d4list.cpp` revision 2 (d87fb09d...dcdc, 427 lines), `literature/d4list-shard-kit-v2.zip` (f081ee18...8f0b) | lines 160 to 238, 280 to 292, 340, 378 to 384 | 2.4. Refined correction (168 to 175): table of 2^15 entries, index a set of the 15 directions; S at most 2 * 2^K because the values are at most 2 (the logs print "phi = 0 1 2 2 2 2 2 2"); `(S << 13) >> K` only for K <= 18, so below 2^33, rounded down, which is the safe side because the correction is added to the threshold (184). Direct bound (197): `112 * (4 * total + (R4 << K)) <= (FLOOR << K)` is exactly 448 (total / 2^K + R4 / 4) <= floor; with K <= 13 the left side is below 2^27. Self-check at every complete partition (210): both sides below 2^52, and the difference `sumB - corr` cannot be negative at a node that survived the test of line 138. All confirmed |
| `hsearch8.cpp` revision 2 (d475ba4d...b21a, 892 lines), `literature/hsearch8-kit-v2.zip` (95835215...3023) | the four tests and their multiplication: lines 157 to 166, 224 to 248, 269 to 291, 397 to 401 | 2.7. **Every comparison with the threshold in 128-bit integers after clearing denominators**: confirmed for the node test (`pruned`), the complete partition (`scoreComplete`) and the penalty test (`penPruned`). **Split bound in 256 bits**: `mulLE` forms both products from 64-bit halves; the high word cannot overflow for factors below 2^128; a sum X <= 0 discards, which is right because the other side was tested positive (280). Sizes recomputed: node test, largest term 13440 G_q T_d (sum of N) 2^K with the sum at most 31 * 15 * 2^30: 2^(65.5 + K) for the list run, 2^84.5 at K = 19; the signed 128-bit range is first passed at **K = 62**, as stated. Complete partition: 2^(42.5 + K), 2^61.5 at K = 19, as stated ("below 2^62") |

**"At most 19 blocks in the logs against 62 needed"**: the field is "largest K" in every log of `hsearch8`. Over the 156 logs of the list run in the 26 archives `literature/runs/hsearch8v2_list_*.zip` my script finds the maximum **19**. I did not read the other 328 of the 484 logs of that statement.

## 3. Remarks

1. `d4bb`, line 204: every word of the command line that is not a known option is taken as the thread count (`atoi`). A misspelt option therefore gives the thread count 0, which is the audit's finding F5 (result line without a search). Read in the code, not tested. The logs of the four runs print "threads 4".
2. `d4bb`, line 209: the test "the 30 cover words add up to 2^64 - 1" would also pass if two fields were 31 and 14; that every field is 15 is the fact that of the two labels of a direction exactly one covers a given point. The statement of the audit is right as it stands (it gives this reason first).
3. `d4bb` and `d4list` take the value N and the orbit size of each root from the root file (audit: F6, and its new check `rootcheck3.py`). Independent of that check: my table gives the same numbers of partitions and of orbits at all four thresholds (Section 4).
4. One of the 40 files `shard_40_*.err` of the run at the floor 4720 is not empty (`shard_40_39.err`, 799 bytes): progress lines "task N / 197311" only.

## 4. The rows recomputed

Script `lit_rows.py`, output `lit_rows.out` (last line "ALL ROWS AS IN THE DOCUMENT: yes"). "My table": `d3_hist.txt` (190,899,322 partitions) and `d3_orbits.txt` (7,118 orbits, down to N = 80,384) of my level-3 programs.

| run | from the log | from my table, or from the files |
|---|---|---|
| `d4bb`, L = 40 | threads 4; 13 roots; 20,048 partitions in the table and in the root file; 2,699 tasks; 17,984,631 nodes; 6,728 complete partitions; best 11,475,615,744, below the target | 20,048 partitions with 15 (82944 - N) < 256 L; 13 orbits whose sizes add up to 20,048; threshold 256 (4860 - L) = 1,233,920 |
| `d4bb`, L = 56 | threads 4; 14; 21,392; 3,285; 343,525,627; 530,680 | 21,392; 14; 1,229,824 |
| **`d4bb`, L = 72** (Claim C1) | threads 4; 93; 181,104; 19,953; 6,791,056,166; 16,671,664; best 11,475,615,744 = the target, on 832 leaves | 181,104; 93; 1,225,728; 448 * 11,475,615,744 = 4788 * 2^30. The 832 dumped leaves (`data/d4_L72_top.*`) all have that value and are pair-free; my `d4canon` reduces them to 11 orbits with 250,880 partitions, "consistency ok": the first 11 lines of my list above 4760 |
| `d4bb`, L = 72, `-kernel` | threads 4; 93; 181,104; 7,840; 1,265,421,661; 3,612,910; 236 leaves at the best value | as above |
| **`d4list`, floor 4720** (Claim C3), 40 logs | shards 0 to 39 each once, one header in all: L = 140, threshold 1,208,320, 8,499,884 partitions, 3,608 roots, 197,311 tasks, threads 4, kernel on, 253,321 task-generation nodes, revision 2; 0 violations; sums: 905,565,837,443 nodes (smallest shard 18,782,983,956), 1,034,931,243 complete partitions, 2,468,153 written | 8,499,884 partitions; 3,608 orbits whose sizes add up to 8,499,884. `F4720.orbits` 37,868 lines; `F4720.pairfree.orbits_solvers_format` 34,810 lines, byte-identical to `orbits.txt` of `solvers/lists/d4_list_f4720.zip` |
| `hsearch8` revision 2, list run, 156 logs | all finished; "roots with value > tau" 5,362 in every log; every root 0 to 5,361 has a root line; tasks run 85,862,480; nodes 4,313,910,692; FOUND 287,724; complete partitions written 945,636; every "must be 0" counter 0; largest K 19 | no expected number of mine for tasks and nodes (5,362 is the number of roots of my own supporting run at the same threshold, `solvers/integer-ranges.md`, Section 4) |

The same counts appear from my side in my own program: with the frame bound alone and no symmetry rule, my `d4search` reaches 6,728, 530,680 and 16,671,664 complete partitions from 13, 14 and 93 roots at the floors 4820, 4804 and 4788 (`solvers/integer-ranges.md`, version 2, Section 7.1).

## 5. What I did not check

- Of `hsearch8.cpp`: everything outside the four tests, about 800 lines (the member keys of 4-bit fields, the 16-bit weights of the split bound, the 8-bit cover counts, the penalty tables, the bounds on X and on N_b that the size estimates use). `hsearch6`, `hsearch2`.
- `d4list.cpp` outside the lines named; `d3table`, `d3orbits`, `d3canon`, `d4canon2`, `mklist*`, the Python checkers, `bb5V`.
- That the programs implement the searches of the paper. Only ranges and types were read.
- Section 3 of the audit (degenerate options): no test rerun. Section 4.2, the other three rows of 4.3, Section 5.
- The 328 logs of the statement "484 logs" that are not logs of the list run.

**Independence.** I read these sources on 19 November, after every run of mine behind a claim and after the repetition for C1. The programs as they stand were written without knowledge of each other. A corrected version of my level-4 or level-5 programs written from now on would no longer have that property.
