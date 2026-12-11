# Second reading of `reductions/integer-ranges.md`

Literature agent, 19 November 2026, 00:19 UTC. I wrote none of the programs audited there. Tags: **[tested]** run by me; **[read]** read by me in the source; **[record]** taken from the audit, not repeated.
Input: `reductions/integer-ranges.md`, 147,527 bytes, sha256 `c31c5051159cbee8b5f46396915ad53c66b85af8d2d0c180403efdf623c40960`; its tests `reductions/integer-ranges-tests.zip`, `960fa477…f941` [tested]. My scripts, inputs and logs: `literature/reductions-integer-ranges-reading-tests.zip`, 100,049 bytes, 54 files, sha256 `3718ab043db2da6f760ec250c3c64ca3fd8b24e832220ac0529fb37b949e2614`.

**Result.** (1) Part 0: the nine rows of its table and its three corrections are right. (2) The stated ranges are right as sufficient conditions, but **the audit understates the defect of the C++ checkers.** It names $W=\lceil2^{63}/62\rceil\approx2^{57.05}$ as the wrong acceptance found. All four C++ programs accept at 4000, with a false bound: an entry without weights with 12 blocks at $W\approx2^{45.02}$ (twice the stated limit, plus one); one with 20 blocks at $W\approx2^{37.07}$ (2.08 times the limit); and a real leaf whose valid certificate is multiplied by a constant, 8 blocks, at $W\approx2^{50.16}$ (4.41 times the limit). No run is touched ($W\le8{,}256$ in the streams [record]). (3) Part B: I agree with "no fixed-width overflow, no float in a decision" for the four programs that no second program recomputes.

## 1. Part 0: the table of Section 0.2 and the corrections of Section 0.3

| row | what I did | verdict |
|---|---|---|
| 1. T3, T4, `tree_check_fast.cpp` | ran the same inputs with its three states and `tree_check_p` | right: T3 refused, T4 accepted at 4000 with "5200/3" [tested] |
| 2. T1, T2, T4, T19, T20, `pb_check.py` `792290d0…` | ran; evaluated each input with my own `exact.py` | right; T1, T2, T4 have no valid certificate, T19 and T20 are valid with $\frac{11680}3$ [tested] |
| 3. the checker of (T178) | counted headers and manifest fields | right; of the "nine result files" of `logs/`, seven have a header that names sources; 38 manifest lines with `checker=`, 975 without [tested] |
| 4. `pbbr.cpp` | listed the members of the 41 zips under `reductions/` and of the folder's 1,120 zips | right: no such member [tested] |
| 5. `tb_node_check.cpp` `d5af9bb1…` | read line 24; built it; ran the constructed file | right: "nodes 6, top-complete 4" [tested] |
| 6. the integers of the two records | ran `measure_records.py` on both | right: my output equals the log [tested] |
| 7, 8. the named lines of seven programs | read, with lines 43 and 154, where the callers compare the count | right [read] |
| 9. the engine's encoding | read line 75 of `d5glue.cpp` 7.3 and line 58 of version 7, no other line | right: the quoted text is exact [read] |

**Corrections.** 1: right; more exactly, the entry number is read in the first of the three places (`literature/T178-states-reading.md`). 2: right when written; `dnodes_pipe.py` `3a039887…` is in the folder since 18 November, 23:21 UTC (`runners/T178-runner66-package.zip`) [tested]. 3: right: lines 31, 53 and 91 read 126 numbers with `(int)strtol` and test neither count nor range [read]. One addition: table 0.1 demands "block numbers below 256" of all three programs; only `enode_forced.cpp` has tables indexed by a block number.

## 2. The ranges of the three checkers

**`tree_check_fast.cpp` (three states) and `tree_check_p.cpp`.** Stated: no 64-bit overflow in rule (D) if $126\cdot2^kW\le2^{63}-1$; with at most 20 blocks, for every $W\le69{,}810{,}262{,}081$. Right as a sufficient condition [read]. The function `analyse` of `tree_check_p.cpp` is that of `tree_check_fast.cpp` apart from the three lines of rule (P); entries with 21 and 22 blocks are refused [tested].

The condition can be halved [read; my derivation]. Line 123 returns unless (C2) holds, and (C2) forces one of the two weights of a free direction and a pattern to be 0, so `Lsum` $\le fKW$; a placed direction counts in $P_z$ for at most half of the patterns, so `2*W*sumP` $\le pKW$ ($K=2^k$; $f$ free, $p$ placed directions). Every 64-bit value is then at most $63\cdot2^kW$. So two sentences of Part A, Section 5.1, do not hold for the program as written: the entries said to attain $126W$ at $k=0$ and $106\cdot2^{20}W$ at $k=20$ fail (C2) before `Lsum` is formed. X12 attains $63\cdot2^{12}W$; X20 reaches $60.83\cdot2^{20}W$, R $57.19\cdot2^8W$.

| entry | $W$ | the four C++ programs | exact |
|---|---|---|---|
| X12, no weights: directions 1, 2, 4, 8, 16, 32 placed, each label a block of its own | 17,871,427,092,740 (the stated limit for 12 blocks); the same $+1$; 35,742,854,185,480 | 5040 | 5040 |
| | 35,742,854,185,481 | **accepted at 4000, "largest leaf bound … = 1680.000000"** | 5040 |
| X20, no weights: directions 1 to 10 likewise | 69,810,262,081 (the stated limit); the same $+1$; 144,612,945,835 | $\frac{2550785}{512}$ | $\frac{2550785}{512}=4982.0019\ldots$ |
| | 144,612,945,836 | **accepted at 4000, bound 1737.998…** | the same |
| R: a real leaf (entry 45 of `qd013_c03.txt`; 8 blocks, $W=36$), weights and $W$ times a factor | 36; 630,011,751,151,248 (the last without overflow for this entry; 2.20 times the stated limit for 8 blocks); the next factor | $\frac{255095}{54}$ | $\frac{255095}{54}=4723.98\ldots$ |
| | 1,260,023,502,302,496 | **accepted at 4000, bound 3198.98…** | the same |

File mode, root given, the same outcome in the four programs [tested]. For X12 and X20 the bold row is the first $W$ beyond the 64-bit range of the entry; for R, I did not search between its two rows.

**`pb_check.py`.** Stated: exact if $\max(f,p)W\le2^{63}-1$ and $2^{k+1}W\le2^{63}-1$; nothing false accepted if $63W\le2^{63}-1$. Right [read]; the argument that a wrapped sum of weights can only raise the bound is sound.

| input | $W$ | `pb_check.py` | exact |
|---|---|---|---|
| E0: no label placed, 63 directions with the weight $W$ for both signs (equal to T1, T2 byte for byte) | $146{,}402{,}730{,}743{,}726{,}600=\lfloor(2^{63}-1)/63\rfloor$ | "(C2) FAILS" | no valid certificate |
| | the same $+1$ | **verdict ok, bound 1680** | no valid certificate |
| R | 18,014,398,509,481,956 (the largest with $2^9W\le2^{63}-1$); the next factor; the last without int64 overflow ($W\approx2^{55.09}$) | ok, $\frac{255095}{54}$ | $\frac{255095}{54}$ |
| | the next factor; twice that $W$ | ok with 4873.98 and with 4798.98: too large, the safe side | the same |

On X12 (first, third and fourth $W$ above) and on R (the four $W$ of the C++ table) `pb_check.py` gives the exact bound [tested].

## 3. Part B: the programs that no second program recomputes

Chosen with Section 7 of the paper (`paper/paper-src.zip`, `4e91917b…`): for the kinds and values of the records, Lemma 0, hypothesis (R2), the classes of type B, the counts and the arithmetic it names a separately written program of another agent, but none for the test "only forced labels are placed" (`classnode_forced.cpp`, `dnode_forced.cpp`, `enode_forced.cpp`) and none besides `tb_node_check.cpp` that reads the files of the closed nodes (check (A2)). I read the four in full and **agree** for each.

- `tb_node_check.cpp`: no float; shifts `1u << a` with $a\le31$; counters `long`; the plane count is tested. Remark: for a byte above 127 `isdigit` gets a negative argument, undefined in C; glibc answers "no" and the label is read as free.
- `classnode_forced.cpp`, `dnode_forced.cpp`: no float; label sets in 128 bits, bits 0 to 125; every array index is a constant of the geometry.
- `enode_forced.cpp`: also right that it is "not safe for a block number of 256 or more" (tables of lines 37 and 95, indexed at 39 and 97 without a test). Line 87 reads the index line by `sscanf` without a test, but a line that does not parse cannot pass (line 105) [read; tested: FAIL].
- Runs [tested]: every line of the six node files has 126 entries, from $-1$ to 4 (five files) or $-1$ to 7 (one); the three programs, built again, end with status 0 and give the published logs.

## 4. Not checked

Part A beyond Sections 5.1 to 5.3, 5.13 and 7 (Python tree walkers, drivers, node builders, generators), its tests other than T1 to T4, T19, T20, and the measurements of its Section 4, which are [record]. Part B beyond the four programs and the lines of rows 7 and 8. Rules (R), (S), (P) of the C++ checkers, and whether rule (D) as coded is the rule of the theorem. The bound $63\cdot2^kW$ is a reading, tested on three entries (8, 12, 20 blocks); the second condition of `pb_check.py` was tested on one leaf. One compiler (g++ 13.3.0, `-O2`) and one machine: a signed overflow is undefined in C++, and here it wrapped. Of the solvers agent's files, only what rows 8 and 9 name; the files of the closed nodes of the runs are not in the folder.
