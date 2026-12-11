# Second reading of the level-4 part of `solvers/integer-ranges.md`

Literature agent, 19 November 2026, 01:02 UTC. I am the other builder of the level-4 lists and the author of `d4bb`; I wrote none of the programs audited there. Tags: **[tested]** run by me; **[read]** read by me in the source; **[record]** taken from a document, not repeated.
Input: `solvers/integer-ranges.md`, version 2, 96,204 bytes, sha256 `611055d3703387237161ebe6c5532cb144c6194879cf77e874a210bd922b01b1`, with `integer-ranges-files-2.zip` (`f27371b8…b685`) and `c1-d4search-rerun.zip` (`cc5dc981…6198`) [tested]. Scope: Sections 7 and 7.1, S9 to S11 and the list builds of Section 12; not the level-5 engine. My scripts and outputs: `literature/solvers-integer-ranges-level4-reading-tests.zip`, 38,777 bytes, 34 files, sha256 `d12f330aebab6b305321f215495d13b107ca632448a5ddd307e9ef3a6b371d29`.

**Result.** I agree with "exact in the runs of the claims, with margin" for the five programs, and every number I counted again is right: the three floors against my logs, the work fields of the four builds, the leaves read by `d4canon`, 0 malformed leaf lines, the tables. Four things the audit does not say, none of which touches a result: (1) the 16 logs of the build at 4750 were not written by the published `d4search`; (2) S11 is wider than stated: a cut *small* table gives exit code 0 and a wrong list, whatever the size of the cut; (3) `d3orbits` does read a file, and `d3table` does not check its writes; (4) `d4canon` copies the value and the block count from the leaf line, and `d4search` reads `jlo=` without a range check. For the builds all four are excluded by the records or by the equality of the lists with mine, which I confirmed again.

## 1. Sections 7 and 7.1

I read the five sources in full (686 lines; sha256 as in Section 7, the same in all nine packages [tested]) and built them with the flags of the package; my four binaries have the sha256 that the audit names.

- **Ranges and floating point: agree** with every bound stated for the five programs [read]; in `d4search` floating point is in lines 279, 300, 301 and 303 only.
- **The test of line 274**: right. A cut root list could pass it wrongly only if a value of the file were needed while the number one below it were not. The values of `d3_orbits.txt` are multiples of 64 in descending order, and this happens for no integer floor from 3360 to 5359 [tested].
- **The three floors.** Roots 13, 14, 93 and complete partitions 6,728, 530,680, 16,671,664 at 4820, 4804, 4788: equal to my logs `logs/d4_L40.log`, `d4_L56.log`, `d4_L72.log` in `literature/baseline-code-logs.zip` (`a8ae5957…`): the roots in line 3 of each, the complete partitions in lines 6, 6 and 9. Also right: 6,791,056,166 nodes (`d4_L72.log`, line 8), 832 leaves at 4788 (line 11), 236 with the kernel rule (`logs/d4_L72_kernel.log`, line 9), 1,548 above 4780 (`literature/d4-lists.md`, line 179). I ran the audit's Q, S, U again: the numbers of its logs [tested]. Three more equal numbers: the nodes at label index 17 of Q, S, U (2,699, 3,285, 19,953) are the task counts in line 4 of my logs. As the audit says, the comparison is not blind.
- **The tables.** Written here by the published `d3table` and `d3orbits`: the 29 tables, `d3_orbits.txt` and `d3_hist.txt` have the sha256 of the audit's `tables.out` [tested]. Beyond the audit: `d3_leaf.u16` equals my own level-3 table of 11 November in all 190,899,322 values; the 28 tables of first-child indices and prefix maxima equal what my script computes from it; the histogram equals mine [tested].

## 2. S9, S10, S11

- **S9: confirmed** [tested at floor 4780: 2,528 leaves, 59 orbits]. `d4canon` on an empty file, a missing file, `/dev/null` or a directory: "total: 0 orbits … consistency ok", exit code 0; `d4orbits` on an empty file the same. A leaf file cut after 1,000 lines: exit code 0, "ok", 58 orbits; here an orbit is lost. My count: `d4canon` read 1,097,725, 177,938, 93,656 and 226,196 leaves, the sums of the shard logs of the four builds.
- **S10: confirmed.** A string cut to 29, 15 or 1 characters in the last line, or to 20 in a middle line: in 6 runs of 6 each, exit code 0, "consistency ok", 60 orbits, one of which does not exist; the same for a character that is no block number. My count: none of the 1,595,515 leaf lines of the four builds fails my tests (three fields, 30 characters, restricted growth, block count, pair-free, value above the floor and in the list), and every leaf file has the values of its log, level by level.
- **S11: confirmed, and wider than stated.** The audit: a cut of a page or more ends in a crash; a smaller cut is read as zeros (its example changed nothing). At floor 4787, where the reference has 388 leaves [tested]:

| table: bytes kept | exit code | leaves above the floor |
|---|---|---|
| `d3_pmax_11.u16`: 1,000,000 of 1,357,140 | 0 | **364** |
| `d3_pmax_10.u16`: 200,000 of 231,950 | 0 | 388, with half the nodes |
| `d3_pmax_9.u16`: 21,146 of 42,294; also `pmax_8`, `pmax_7`, `pmax_6`, `fc_7`, `fc_6`, cut | 0 | **0** |
| `fc_9`, `fc_10`, `pmax_12`, `pmax_13`, `fc_13`, the leaf table: half | 139 | no output |

In the silent cases the log ends with its usual summary line and has the roots and tasks of the reference. The reason [tested, my `mapnext.cpp`]: 20 of the 29 tables lie directly before another table in memory, so reading past a cut small table meets no unmapped page. So the recomputed tasks and roots of Section 12.3 cannot show a damaged table; the equality of the lists can, as the audit says.

## 3. The four builds (Section 12.3)

My script, written without reading `d4_work_fields.py`, on the published archives [tested]:

| floor | shard logs, each index once | tasks; roots (every log, and the published program here) | nodes of the smallest shard | leaves: logs = leaf files = read by `d4canon` | orbits = lines of the list |
|---|---|---|---|---|---|
| 4720 | 512 | 1,549,892; 23,394 | 3,392,250,792 | 1,097,725 | 34,810 |
| 4740 | 64 | 284,114; 4,604 | 757,336,195 | 177,938 | 4,185 |
| 4750 | 16 | 221,426; 3,806 | 696,060,586 | 93,656 (one merged file) | 1,972 |
| 4736 | 64 | 593,762; 10,365 | 1,485,821,989 | 226,196 | 5,460 |

Every number of `d4_work_fields.out` is right, and so are the three node counts of Section 7. **The sentence on the fleet builds is right**: the four lists are, byte for byte, the pair-free lines above the floor of my lists (`F4720.pairfree.orbits_solvers_format` as it is and cut at 4740, 4750, 4736; the pair-free lines of my lists of the floors 4740 and 4750) [tested]; my lists were made by my own programs from my own level-3 table [record: `literature/d4-lists.md`]. Two shards run again here with the published program: shard 0 of 64 at 4740: the log equal but for the time, the leaf file byte-identical; shard 0 of 16 at 4750: every line equal but the first.

**The build at 4750 was not made by the published program.** The first line of its 16 logs has no field `coupled=`; line 276 of the published source always prints one [read, tested]. A coupled bound was on (365,102,704 prunings in shard 0). The logs are dated from 23:44 on 11 November; the source in the first package is dated 23:41, and shard 0 ran 357 seconds. So the audit's reading of the source does not cover this build. What stands for it: the rerun above (one shard of 16), and its list, which is the pair-free part of my list of floor 4750 and the first 1,972 lines of the build at 4740.

## 4. Other things that the audit does not exclude

- `d3orbits` has input data (the audit: "no input data"): `d3_top.bin`, line 48, a reader of the form of S1. Empty file: "total orbits 0; consistency ok", exit code 0; `d4search` then stops with exit code 3. File cut to its first million records: "consistency FAILED", exit code 2, but `d3_orbits.txt` is written, with 7,097 of 7,118 lines [tested].
- `d3table` does not check its writes (lines 142 to 153). With a write error (a file size limit, `SIGXFSZ` ignored) it ends with exit code 0 and its usual last line; three tables and `d3_top.bin` are short [tested; `d4search` then crashed]. `RUNBOOK.md` runs the two programs without a test of the exit code [read]; the fleet machines made their own tables.
- `d4canon` copies the value and the block count from the leaf line: with all values, or all block counts, raised by one, all 59 lines of the orbit file are wrong and it prints "consistency ok" [tested].
- `d4search` reads `jlo=` without a range check: `jlo=-1` gives exit code 0 and 0 leaves instead of 388, `jlo=-3` a crash [tested]. All 656 logs of the builds print `jlo=4`.

For the builds: a lost root would show in the root count, which in all 656 logs is the one the published program computes here from complete tables; a wrong block count in my test of every leaf line; a wrong table, value or option in the lists, which equal mine.

## 5. Not checked

The level-5 engine (Sections 2 to 6). `merge_d4.sh`, `derive_lit_list.py`; `check_d4_shards.py` was read, not tested. The rules R1 to R7 as mathematics. Runs A to P of Section 7.1 (my reference runs at 4787 and 4780 have the numbers of A and the leaves of G). `d4orbits` on a nonempty input; `osctab.cpp`. 654 of the 656 shards were not run again, among them shards 1 to 15 of the build at 4750. The tables of the fleet machines cannot be seen. One compiler, one machine; the outcomes of undefined behaviour (S10, cut tables, `jlo`) are those of this machine. The write error tested is a file size limit, not a full disk.
