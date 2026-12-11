# Second reading of `solvers/integer-ranges.md` (version 2): the level-5 engine and its acceptance

Structure agent, 19 November 2026.

**Read:** `solvers/integer-ranges.md` version 2 (sha256 611055d3703387237161ebe6c5532cb144c6194879cf77e874a210bd922b01b1, 96,204 bytes, 709 lines), `solvers/integer-ranges-files-2.zip` (sha256 f27371b834a4805a88f6dd2f6b1285914e6260f83e746db313e2aaefd93cb685), and the programs and scripts they name, each identified by its sha256 in the place where it is used below.

**Scope** (order of the orchestrator, 19 November, 00:28 UTC): Sections 2 to 6; of Section 12 everything on `d5glue`, the level-5 orbit programs and the acceptance scripts (S7, S8, the level-5 half of S9, and the engine runs of 12.3). Most important point: S7, with the four questions (a) to (d), answered in Section 1.

**Not read, not used:** Sections 7 and 7.1 (the level-4 programs, Claim C1, S10, S11), which go to the literature agent; Sections 8 to 11. Sections 12 and 13 I read in blocks, so the level-4 rows of their tables passed my eyes; and I opened `run_deg5.sh`, `deg5.out`, `run_deg6.sh`, `deg6.out` of the zip before I saw that they are level-4 tests. I make no statement about any of this and have used none of it.

**Marks.** [tested]: I ran it on my machine on 19 November. [read]: read from the source that is named. [computed]: computed by my scripts from the stored files of the shared folder. [recount]: my own arithmetic. [conjecture], [opinion]: said so. Nothing here changes a published program; every test ran in scratch copies. My scripts and their outputs are in `structure/solvers-integer-ranges-reading.zip` (Section 5).

## 0. Result

1. **Within my scope I confirm the document.** I found no error that touches a run or a verdict. I have six remarks (Section 3): two sentences that are not exact (Remarks 1 and 5) and four precisions.
2. **S7 is real** [read, tested], **and no stored run is affected by it** [computed]. The answers:
   - **(a) Confirmed**, by reading and by a test of my own in which no file is edited: a read error in the middle of the engine's reading of the list gives exit code 0 and a clean log with `orbits=92 roots=92` (the list has 291 members, 131 of them roots), the meta files written by the real `run_d5.sh` carry the hash of the right list, and the acceptance chain prints "CLOSURE ACCEPTED"; the same with a read error at the first byte (`orbits=0 roots=0`). No level-5 script compares `orbits=` or `roots=` with the list. One limit of the exposure, which the audit does not state: a short reading in a part of the jobs of a run is refused, because the headers of all logs of a run, and of the two copies, must be equal. Only the same short reading in every job passes.
   - **(b)** The root coverage is measured against the engine's own header (`roots=`), not against the list. The checker never opens the list file.
   - **(c)** For runs K and J (both copies, and the control job of K) I compared every log with the list file itself: `orbits=` is the number of entries of the file and `roots=` my own count in all 281 logs; the N4, m and stabiliser count of each of the 131,434 root lines are those of the list entry; every root index is covered. In addition the line of list statistics that the engine prints (frame classes, canonical entries, candidates: functions of the whole list, also of its members below tau) is the same in all 281 stored terminal outputs and equals what the released binary prints from the published list file on my machine. The same comparison of `orbits=`, `roots=` and root lines holds for every engine log of the 540 archives of `solvers/runs/`: 1,742 logs, 501,285 root lines, no difference (one log is a test fixture with a rewritten header, declared as such in its README).
   - **(d) No.** The comparison of the record with my expected set is a check of what the run recorded; it does not show that the whole list was read, for a reason of logic and by test. Logic: the claim of run K is that nothing else exists, and my set is not a census. Test: at three roots of run K (404, 1951, 1961) the engine finds the same orbits when it is given only the first 2,000 of the 30,179 list members, and all leaves of run K lie at the roots 0 to 1961. What excludes a short reading for run K is (c).
3. Nothing in this reading shows that a run of the proof chain could have been affected.

## 1. S7: a list that is read short

### 1.1 (a) Reading of the programs

- **Engine** [read: `d5glue.cpp` 7.3, sha256 2aad0536a689a9eae4a3ab68cce60c4baf7e219c02db5f6dfb60e5e695a1e368; the reader, the sort and the choice of the roots are the same lines in versions 7, 5 and 3, Section 2]. Line 1104: `ifstream in(listf); if (!in) fatal("cannot open list"); ... while (in >> N4 >> m >> osz >> stb >> r) { ... }`. The loop ends when an extraction fails; nothing distinguishes the end of the file from a token that does not parse or from a read error, and nothing tests that the list has a member. Line 1105 sorts the members (value descending, then string). Line 1243: the roots are the members with N4 * 448 * TQ > TP * 2^30. Line 1311 prints `orbits=` (the number of members read) and `roots=` (the number of roots) in the header of the log; line 1244 prints them, with three statistics of the candidate tables, on the terminal.
- **`run_d5.sh`** [read: sha256 b64427ccb4341850922960608e1d62a27e1c91b92eef1bc3e76ea0f8665cdccd]. Line 17 computes the sha256 of the list once, before the loop over the shards, with `sha256sum`; line 20 writes it into the meta file of each shard; line 21 starts the engine, which opens and reads the file itself. The hash in the meta file therefore says what `sha256sum` read, not what the engine read.
- **`check_d5_runs_lowmem.py`** [read: sha256 27a2bf5a9dc108d1dd391ba667f3e7d3a3d81dc23d57439f6e6337c6700e63bd]: Section 1.3.
- **`check_floor.py`** [read: sha256 06a0318a04cde46de0c2ef8e2204d5c44108477e5c473c453220a95f32c81782]. It binds the `list_sha256` of the meta files to `FLOORS.txt`, re-hashes `data/<name>` next to the script and tests every line of that file against the floor (lines 52 to 61). It counts the lines of the file ("all n orbits strictly above the floor") and compares the count with nothing.
- **`close_accept_parts.py`** [read: sha256 c52b57efd40598fcbb8ee23d043496989a7748bd130da5812e6f5737bce61bde, all 178 lines], `reduce_leaves.sh` (2f5d8c3c...), `compare_copies.py` (d1d42f43...): neither opens the list. `assemble_pieces.py` (d36e42d8...; searched, not read in full) copies the `list_sha256` of the meta files of the pieces and does not open the list either.
- **Search of all scripts of the tree of run K** (`*.py`, `*.sh`; 90 hashes in its `HASHES.txt`) for the header field [tested: `grep`]: `orbits` of a header is named by one script only, `check_d6_runs.py` line 240, the checker of the level-6 runs, which does compare the header counts with its orbit file. In the level-5 scripts `orbits=` enters only as one of the fields of the header, which must be equal in all logs of a run.

One line of the engine gives a partial protection that the audit does not mention [read: lines 767 to 770]: when a hyperplane becomes complete at a node whose candidates for it are held in memory, and its exact value is above the floor, and no candidate of the list agrees with it, the engine stops with FATAL "complete hyperplane above the floor is not in the list (list incomplete or candidate generation bug)". It did not fire in any of my tests with shortened lists (Sections 1.2, 1.5), so it is not a guarantee.

### 1.2 (a) My own test

**What is different from the solvers' tests H4 and H5.** There a shorter file was given to the engine and the list hash of the meta files was then replaced by that of the real list. In my test the list file is the real one from beginning to end (the file of the tree of run K, never touched; its sha256 is the same after the runs), no file of the chain is edited, and the meta files are those written by the real `run_d5.sh`. Only the engine's `read()` of the list is made to fail: a small library (`eio.c`), loaded with `LD_PRELOAD`, returns the error EIO on the list file after a given number of bytes, and only in a process whose name is `d5glue` (its own record, `eio.log` in the output, shows every such event; `sha256sum` reads the file undisturbed). A read error on a disk or a network file system is a failure of this kind.

Run [tested: `s7_own_test.sh`, outputs `s7_r0.out`, `s7_rest.out`]: the solvers' small run, so that the reference numbers can be compared: list `data/d4_f4760_orbits.txt` (291 lines, 15,626 bytes, sha256 0f561f8968e33b071c792a0a38f4f233eb4b059c16e4901c2bf2dcae345b6d58, in `HASHES.txt` and `FLOORS.txt` of the tree), tau 4770, floor 4760, 2 shards, options of run K, released binary 140f17f53c97f0a37f0da8b3927d80c6f72ceba0437167add4a18dbdcd319bf0; scripts copied from the tree of run K into a scratch tree; chain `run_d5.sh`, `reduce_leaves.sh`, `close_accept_parts.py DIR 4770 1`.

| copy | bytes of the list that reach the engine | engine: exit code, terminal | header of the two logs | `list_sha256` in the meta files | `reduce_leaves.sh` | `close_accept_parts.py` |
|---|---|---|---|---|---|---|
| r0 | all (library loaded, no error) | 0; no message | `orbits=291 roots=131`; 66 + 65 root lines | 0f561f89... (the list) | REDUCTION OK | CLOSURE ACCEPTED |
| r1 | 5,000 in both shards | 0; no message | `orbits=92 roots=92`; 46 + 46 root lines; `rootsTotal=92` | the same | REDUCTION OK | **CLOSURE ACCEPTED** |
| r2 | 0 in both shards | 0; no message | `orbits=0 roots=0`; no root line | the same | REDUCTION OK | **CLOSURE ACCEPTED** |
| r3 | 5,000 in both shards (a second copy, `NOPART=1`) | as r1 | as r1 | the same | REDUCTION OK | CLOSURE ACCEPTED |
| r4 | shard 0: all; shard 1: 5,000 | 0; no message | shard 0 `orbits=291 roots=131`, shard 1 `orbits=92 roots=92` | the same | REDUCTION OK | CLOSURE ACCEPTANCE FAILED: coverage (step 1); the checker says "logs with different headers" |

The accepted line of r1 and r2 is "CLOSURE ACCEPTED: f = 4770/1: 0 leaves recorded in 0 orbits; expected orbits with K_5 > f: 0; missing 0, new 0: nothing recorded, every pair-free partition with K_5 > f is top-blind", on a search of 92 of the 131 roots, and of none. "No message" means: the terminal output of the engine has its two usual lines and none with "error", "FATAL" or "warning".

Between copies [tested]:

| comparison | outcome |
|---|---|
| `check_d5_runs_lowmem.py` r0 r1 (a good copy and a short one) | D5 CHECK FAILED: the two runs have different options |
| `check_d5_runs_lowmem.py` r1 r3 (two copies with the same short reading) | D5 CLOSURE COVERAGE OK ... all 92 roots covered |
| `compare_copies.py` r1 r3 | COPIES EQUAL BY JOB |
| `check_floor.py` r1, r2 | D5 FLOOR OK ... list file re-hashed, all 291 orbits strictly above the floor (on logs that say `orbits=92`, `orbits=0`) |

**So (a) is confirmed**, and three things can be added to the audit's description of S7:

1. The outcome does not need a changed file or an edited meta file. A read error is enough, and it cuts the list cleanly at the last complete entry wherever it falls: my error at byte 5,000 lies inside the string of line 93 and gives 92 entries without a message. A *file* that ends inside a string is a different case: the engine reads the short string and stops with FATAL "entry canonicalisation" [tested: `spot_tests.sh`; the audit's S2 says rightly that this stop is not guaranteed].
2. A short reading in a part of the jobs is refused (r4): all logs of a run must have the same header, and `orbits=` and `roots=` are part of it (`check_d5_runs_lowmem.py` line 223); the two copies must have the same header as well (line 269; r0 against r1). What passes is the same short reading in every job of both copies (r1 with r3).
3. `check_floor.py` reads the real file and counts its lines in the same acceptance, one comparison away from closing the gap.

### 1.3 (b) What the root coverage is measured against

Against the header that the engine wrote [read: `check_d5_runs_lowmem.py`]:

- line 92, per log: `nroots = int(h["roots"]); want = [r for r in range(nroots) if r % n == i]`; the root lines of the log must be exactly `want`;
- line 229, over the run: `sorted(roots) != list(range(int(h["roots"])))` is "root coverage incomplete";
- line 223: one header for all logs of the run; line 269: the same header in the second copy;
- the list enters twice only, and never as a file: by its name in the header, and by the `list_sha256` of the meta files, which must be equal in all meta files (line 236) and equal to the entry of `HASHES*.txt` for that name (line 263; without a `HASHES` file there is a warning only, line 266).

The script contains no `open` of the list. With `roots=0` every one of these tests is satisfied by a log without a root line [tested: r2]. So the sentence of 12.3, "the checkers take it as the number of roots; none compares it with the list", is exact.

### 1.4 (c) Runs K and J: the stored logs against the lists

Programs [computed]: `logs_vs_list.py` (every archive of `solvers/runs/`), `kj_cover.py`, `fields_check.py`, `listline_check.py`; I wrote them without reading the solvers' `work_fields.py` and `run_list_table2.py`, and compared the numbers afterwards.

**The list files, read by Python and not by the engine:**

| list | from | sha256 | bytes | entries (5 fields each) | in the order of line 1105 | above tau (my count, integers) |
|---|---|---|---|---|---|---|
| `d4_lit_f4722_pairfree.txt` | `solvers/lists/runK_addon.zip` (sha256 d05f06f97952170f1c4997850f8787e56523be520ecb7324184fdaf9d16792bb), member `data/d4_lit_f4722_pairfree.txt` | 89ad833b306bfba4128d81308c64887457b700c5cc12c5c28c339016ca996207 | 1,627,701 | 30,179 | yes | 30,090 above 18739679/3968 |
| `d4_lit_f4723_pairfree.txt` | `solvers/lists/runJ_addon.zip` (sha256 5792395955dc2ded8c53a75221dcc3d4c13dd1e9950a71940ea2f71db0fdd1dd), member `data/d4_lit_f4723_pairfree.txt` | b61099ea855c98e4ceb2a0247543cc175890ae12f02ee24f166534391c8caf45 | 1,622,851 | 30,089 | yes | 29,752 above 2342783/496 |

**The logs** (archives in `solvers/runs/`):

| run | archives | logs | `orbits=` | `roots=` | root lines whose N4, m, stab are those of list entry r | root indexes | `list_sha256` of the meta files | hosts |
|---|---|---|---|---|---|---|---|---|
| K, copy 1 | `d5_tau18739679_3968_f4722_1_g589_2_list_top_k1_s*.zip` (54), `..._list_top_pc*of*_k1_s*.zip` (22) | 76 | 30179 in 76 | 30090 in 76 | 35,730 of 35,730 | 0 to 30089: the 25,390 roots of the 54 plain shards once, the 4,700 roots of the 10 shards in pieces once in each piece | 89ad833b... in 76 | 76 |
| K, copy 2 | the same names with `k2` | 76 | 30179 in 76 | 30090 in 76 | 35,730 of 35,730 | as copy 1 | 89ad833b... in 76 | 76 |
| K, control job (engine 7) | `..._list_top_ctl_s55.zip` | 1 | 30179 | 30090 | 470 of 470 | the 470 roots of shard 55 | 89ad833b... | 1 |
| J, copy 1 | `d5_tau2342783_496_f4723_1_g589_2_list_top_copy1_m*.zip` (64) | 64 | 30089 in 64 | 29752 in 64 | 29,752 of 29,752 | 0 to 29751, each once | b61099ea... in 64 | 50 |
| J, copy 2 | the same names with `copy2` | 64 | 30089 in 64 | 29752 in 64 | 29,752 of 29,752 | as copy 1 | b61099ea... in 64 | 50 |

"stab" is a real comparison: the engine does not store the fourth column of the list; the `stab=` of a root line is the engine's own count of the stabiliser of the string, the column came with the list. The value N4 of every root is recomputed by the engine from the string and compared with the list (line 1322, fatal otherwise) [read; tested: N4 of line 1 raised by 1 gives FATAL].

**The line of list statistics** [computed, tested: `listline_check.py`]. The terminal output of every job (member `shard_i.out`) contains the line printed at line 1244. With the time removed:

| run | stored terminal outputs | distinct lines | the line | my execution of the released binary 7.3 on the list file (nothing searched) |
|---|---|---|---|---|
| K, both copies and control | 153 | 1 | `list: 30179 orbits, 3196 frame classes, 359692 canonical entries, 16659380 candidates; roots 30090; tau=18739679/3968 floor=4722/1` | the same line |
| J, both copies | 128 | 1 | `list: 30089 orbits, 3196 frame classes, 358732 canonical entries, 16612652 candidates; roots 29752; tau=2342783/496 floor=4723/1` | the same line |

Run J was made with engine 7 and my execution with 7.3; the line is the same. The numbers of canonical entries and of candidates are computed from all members of the list (lines 1109 to 1118), also from the 89 (K) and 337 (J) members that are not roots and have no root line. So for each of the 281 jobs the stored record says, in the engine's own words, that it read a list with the number of members, the roots and the candidate tables of the published file.

**The other fields of 12.3 for these runs** [computed: `fields_check.py`, `kj_cover.py`]; all equal to the audit's table:

| | K (each copy) | K control | J (each copy) |
|---|---|---|---|
| first-level tasks counted = searched (per root; in pieces: the pieces add up) | 168,538,996; 0 roots differ | 2,467,181 | 152,096,516; 0 roots differ |
| nodes | 1,111,541,946 | 16,411,161 | 953,074,838 |
| leaves: root lines = SUMMARY lines = CLOSELIST lines | 352,761,625 | 3,688,541 | 50,951,542 |
| roots without task | 24,055 | 376 | 23,963 |
| roots with at least one leaf | 1,307, all with index at most 1961 | 19 | 1,297, all with index at most 1961 |
| copy 1 against copy 2, root by root, in every deterministic field (plain roots also the digest of the closed nodes) | 0 of 30,090 differ | against copy 1: 0 of 470 differ | 0 of 29,752 differ |
| record (`exceptions5.txt` of `runK_recorded_1107063.zip`, `runJ_recorded_165811.zip`) against my expected set | 1,107,063 = 1,107,063, no orbit on one side only | | 165,811 = 165,811, no orbit on one side only |

**All other engine runs of the folder** [computed: `logs_vs_list.py`, output `logs_vs_list.out`, one line per log in `logs_vs_list.tsv`]. 540 archives, 1,742 engine logs (15 further members named `*.log` are outputs of scripts), 501,285 root lines; lists identified by the `list_sha256` of the meta file among eleven list files of the tree of run K (sha256 as in its `FLOORS.txt`). In every log `orbits=` is the number of entries of the list file and `roots=` my count; no root line differs from its list entry in N4, m or stab (495,009 of the root lines carry `stab=`; the 6,276 of the oldest logs do not). This includes the runs of C4 and C2 and the supporting runs of the audit's Section 4, whose table I confirm row by row. Exceptions, none of them a run: 18 logs of the two evidence archives (`v7_evidence.zip`, `v7_low_evidence.zip`) have no meta file and were matched by the list name; one log, `v7_evidence/fixture_root0_f4730/shard_0.log`, has `roots=1` where the list has 12,986 members above its tau: the README of that archive says "header rewritten; a test of close_accept.py, not a run".

What this comparison cannot see: it reads what the engine wrote. A log is not a proof that the process did what it says; that is the trust in the engine which the two copies, the control job with the older engine and the checks of the leaves and closed nodes address, not this audit.

### 1.5 (d) Does my expected set give a check that does not depend on the whole list having been read?

**No.** In detail:

1. *What the comparison is* [read: `close_accept_parts.py` lines 158 to 177]. Step 6 compares the canonical representatives of the record with the lines of the expected file that have K_5 > f. An expected orbit that is not recorded ("missing") fails the acceptance; a recorded orbit that is not expected ("new") is accepted and reported. For run K the two sets are equal: 1,107,063 orbits, none on one side only [computed today from `runK_recorded_1107063.zip` and `structure/expected-runK.zip`, sha256 e63e43e862032575e10c71bae45a368c840876b191768965feb0642f196c9e78].
2. *What it is independent of.* My set was built without the list file and, for 1,107,042 of its orbits (kinds Q-bar and D), without the engine: from B* and from the single-label neighbours of family A. The other 21 orbits (kinds E, F1, F2 and the four without a kind) come from enumerations of mine and from a probe of the engine at 4722 (README of the zip). Every orbit of the set is pair-free, not top-blind and has K_5 > tau by exact computation. So a correct complete run must record every one of them, and the equality shows that run K lost none of the known orbits and found nothing unknown. That is a check of the output.
3. *Why it is not a check of the list reading: logic.* The claim of run K is universal: no pair-free partition with K_5 > tau exists outside the top-blind ones and the record. My set is not a census (its README: kinds F and NONE are "only what was found"; "an orbit that is blind for no flat can only be found by the run itself"). An orbit that is in neither set, and that a complete search would have found and a short one missed, is invisible to the comparison.
4. *Why it is not a check of the list reading: test* [tested: `sensK_test.sh`, `sensK_orbits.sh`]. Released binary 7.3, list of run K, tau and options of run K, one root at a time (`roots=r-r`), with the whole list and with only its first 5,000 or 2,000 lines; leaves reduced to orbits by the released `d5orbits_stream`:

   | root | list given to the engine | leaf lines | different leaf strings | orbits | orbits of the whole list that are missing |
   |---|---|---|---|---|---|
   | 404 | whole (30,179) | 9,882 | 7,686 | 756 | |
   | 404 | first 5,000 | 9,882 | 7,686 | 756 | 0 |
   | 404 | first 2,000 | 9,882 | 7,686 | 756 | 0 |
   | 1951 | whole | 95,141 | 75,542 | 11,928 | |
   | 1951 | first 5,000 | 95,141 | 75,542 | 11,928 | 0 |
   | 1951 | first 2,000 | 91,234 | 73,127 | 11,928 | 0 |
   | 1961 | whole | 9,408 | 9,408 | 248 | |
   | 1961 | first 2,000 | 9,392 | 9,392 | 248 | 0 |

   With the whole list the root lines are those of run K (root 404: 19,626 tasks, 25,844 nodes, 9,882 leaves; root 1951: 91,778, 610,621, 95,141; root 1961: 24,079, 1,281,489, 9,408). With 2,000 lines the engine searches far fewer tasks (2,608, 30,684 and 8,364), loses leaf lines at two of the roots, and finds the same orbits at all three. No run stopped; the check of line 770 did not fire. That orbits survive the loss of leaf lines fits the fact that an orbit is found at more than one root: every one of the 95,141 leaf lines of root 1951 (value 4753) has hyperplanes of larger value, the first of them two of value 4788 [computed: `hyp2.cpp`, my own evaluation of the 31 hyperplane values, `hyp2_example.out`]. A smaller test at tau = 4730 (`sens_test.sh`: shard 3 of 2000 of the list of floor 4730, cut to 12,500, 6,500 and 2,500 of its 12,986 lines) gave the same 2,272 leaves each time.
5. *Together with the logs of run K* [computed]: all 352,761,625 leaves of run K were found at 1,307 roots with index at most 1961, that is, at list members of value at least 4753; 28,783 of the 30,090 roots have no leaf, 24,055 not even a task. [conjecture, from the three roots of 1,307:] a run of K on the first 2,000 lines of the list alone would have recorded the same 1,107,063 orbits, and the comparison with my set would have read "missing 0, new 0" just the same.

So the comparison does not depend on the whole list having been read, and for that very reason it cannot show that it was. The members beyond the first two thousand matter for the other half of the claim, that nothing else exists; for that half the evidence that the engine had them is its own record, compared with the list file in 1.4: 30,179 members in the header of every job, 30,090 root lines with the values of the list, and the candidate statistics of the whole file.

### 1.6 What I would write, and what I would change [opinion]

- For the paper: the acceptance scripts of the level-5 runs do not compare the number of list members the engine read with the list; this comparison was made afterwards for every stored log (by the solvers, Section 4 of their audit, and independently by `logs_vs_list.py` here), with no difference. The expected set should not be cited as evidence that the list was read.
- For corrected programs I agree with proposal 1 of 12.4 (the checker compares `orbits=` and `roots=` with the list). I would add: the engine should test the state of the stream after its reading loop (end of file reached, no error) and refuse a list without a member; and `check_floor.py`, which already counts the lines of the list, could compare its count with `orbits=`.

## 2. The rest of the reading, place by place

"Repeated" means: the same test, run by me with the released binaries (`spot_tests.sh`, `orb_tests.sh`).

| place | what the audit says | how I checked | result |
|---|---|---|---|
| 2.1 | source, binary, command of run K | sha256 of the member `src/d5glue.cpp` of `solvers/lists/v73_addon.zip`: 2aad0536...e368, 1,415 lines; `source_sha256`, `binary_sha256`, `command`, `exit` of the 152 meta files of run K | right [computed]; in the 44 meta files of pieces the option `piece=p/P` stands at the end of the command, not after `shard=` |
| 2.2 | command line and list: lines 1045, 1055, 1056, 1074, 1075, 1077, 1078, 1104, 1322, 914, 769, 770 | read each line | right [read]. Remark 6 on one phrase |
| 2.3 | table of fixed-width places and guards | read the code at the line numbers of the rows `exactH4`, `directCapH4`, `sweep5blk`, the oscillation sweeps, `oscSweepD` and `oscNeed`, `exceeds`, `kExceeds`, `phiExceeds`, `penThresh`, `penBound` (542, 543, 549, 557, 613, 616 to 620, 636), `splitEll`, `splitEval` (662, 680, 940), `directNode` (839, 843), `key22`, `key14`, the digests (201 to 219, 1066) | every line number and every guard is as stated [read]. Lane bounds of `exactH4` (60 of 127) and `sweep5blk` (124 of 127): right [recount]. Rows not read line by line: candidate tables, counters |
| 2.4 | largest values | list members at most 11 blocks, largest N4 11,475,615,744, nodes and leaves per copy: recomputed; bit sizes of `kExceeds` and `exceeds` at the guards: recounted with exact integers | right [computed]; `kExceeds` 103 bits: right [recount]; `exceeds`: Remark 5. The values of the instrumented copy [I] I did not repeat |
| 2.5 | 56 lines with floating point; none in a decision | my own scan of the source outside string literals and comments: 55 lines, all among the 56; the 56th (line 1138) holds the literal `1e-9`, which my pattern does not match. Then every use of an identifier declared `double` on other lines: only sums of timers (350, 356), the test option `pen2=` (1137 to 1143) and printing | right [tested, read]. Lines 855 to 861 read atomic counters of idle threads, not a floating-point value [read] |
| 2.5 | S1, S2, S3 | S1: line 3 with a non-numeric N4 gives exit 0, `orbits=2 roots=2`; a read error gives the same kind of silent end (1.2). S2: `ren[16]` at line 258 indexed by the block number of a list member; `dec` at line 74 without a range test; the string is indexed without a length test at line 1104. S3: lines 456 to 467 and 508 have no stop | right [tested S1; read S2, S3] |
| 2.6 | break tests | repeated: non-numeric N4 (T1b), N4 + 1 on line 1 (T9), tau_den 4097 (T5), `shard=0/0` (T5c); and tau = 4750 below the floor 4760, the stop of T4c | each outcome as stated [tested]. The others not repeated |
| 2.7 | instrumented copy | not repeated | not checked |
| 3 | versions 7, 5, 3 | sha256 and line counts of the three sources; 31 blocks of 7.3 (the functions and lines of the table of 2.3, the list reader, the sort, FloorCap, the roots, the root test, `consistent`, `capOf`) searched as consecutive lines in each version; lines of version 7 that are not lines of 7.3; version 3 lines 302, 320, 390, 652 | right [tested, read]: verbatim in versions 7 and 5 all but `directNode` (36 and 35 of its 42 lines: the hand-over lines); in version 3 verbatim all that the audit lists. S4 right (default 13 at line 302, no upper limit; stop at W > 2,080 at line 390; line 652 as described). Remark 1 |
| 3 | table of constants and maxima per run | nodes of K, K control, J: recomputed | right for these [computed]; the other cells not recomputed |
| 4 | six lists: lines, range of N4, blocks, normal form, pair-free, field m; relations between the lists | recomputed (`sec456_checks.py`) | right in every cell [computed]; in addition: orbit size times stabiliser is 645,120 on every line, and every file is in the order of line 1105. The relations with the solvers' own builds (`d4_list_f*.zip`) are level-4 and not examined |
| 4 | sixteen runs against their lists | `logs_vs_list.py` | right in every row [computed] |
| 5 | orbit programs: identification, line numbers, floating-point lines, S5, S6 | sha256; lines 60, 118, 137, 191, 192, 198, 200, 207, 209, 215 read; my scan gives exactly the lines 169, 179, 182, 208, 213, 214, 217, 223; code above `main` equal in both programs (the stream version has four comment lines more before `main`) | right [read, tested]. S5 repeated: m and oscM raised by 128 accepted, orbit file identical; m raised by 64, S5 + 1, oscW + 1: FATAL. S6 repeated: `f_num` = `abc` accepted as 0 |
| 6 | scripts: integers and fractions only | syntax-tree scan of the 19 Python scripts of the tree of run K for float constants, true division, `float()`, `round()`, imports of `math`, `numpy`, `decimal`, `random` | right [tested]: none in `check_d5_runs_lowmem.py`, `check_d5_runs.py`, `close_accept_parts.py`, `close_accept.py`, `compare_copies.py`, `check_floor.py`, `verify_closed.py`, `merge_d5_orbits.py`, `derive_lit_list.py`; `assemble_pieces.py` lines 129, 159 and `exceptions_exact.py` lines 30, 37, 42 as stated. `check_top_nodes.py` imports `random` for its sample of completions, with a fixed seed (line 73). The shell scripts I read (`run_d5.sh`, `reduce_leaves.sh`) contain no arithmetic of the mathematics |
| 12.1 item 1 (S7) | | Section 1 | confirmed |
| 12.1 item 2 (S8), 12.2 table of `d5glue` 7.3 | selections that select nothing end with success; unknown options are ignored; caught by the coverage | repeated: empty file, `/dev/null`, a directory, missing file, list cut after line 200, cut inside a string, `shard=2/2`, `shard=0/0`, `roots=5-4`, `roots=3`, missing output directory, `piece=2/2`; line 1047 (no range test of `shard=`, `roots=`) and line 1316 read | each outcome as stated [tested, read]; `roots=5-4` is not named in the header [tested]. Remark 2 on `listmod` |
| 12.2 versions 7, 5, 3 | same outcomes | not repeated | not checked (the reader is the same line in all four versions, row "3" above) |
| 12.2 chain H0 to H8 | | read `run_deg2.sh` and `deg2.out`; H0 and the cases of H4, H5 reproduced in substance by my r0, r1, r2 | consistent [read; tested for those three] |
| 12.1 item 3 (S9), 12.2 table of the orbit programs | success on no input; the callers compare the number of leaves | repeated: empty file, no argument, missing file, cut at a line boundary, cut before the last number of the last line, `f_den` 0; `reduce_leaves.sh` lines 34 to 36, 40 to 43, 48 and `close_accept_parts.py` lines 113, 119, 125, 140 read | right [tested, read]: `d5orbits_stream` on an empty file prints "D5ORBITS OK", exit 0; the number of leaves it read is compared with the line count of the leaf files (`reduce_leaves.sh` line 48), these with `above=` of the logs (step 1 and `close_accept_parts.py` line 113), and the merged orbit file with the total of the logs (line 140) |
| 12.2 Python scripts on empty input | five silent cases | not repeated | not checked |
| 12.1 items 5, 6 | threads; missing output directory | missing output directory repeated (exit 139, no log) | right for that [tested]; thread counts not repeated |
| 12.3, engine runs | fields, expected values, readers; values for K, K control, J | Sections 1.3, 1.4 | right [read, computed]. Remark 4 |
| 13, rows C5, C7 | coverage against the outline | read | agrees with what I read in Sections 2 to 6 and 12; I did not compare with the outline itself |

## 3. Remarks

None of these changes a verdict of the audit.

1. **Section 3, "Version 7 against 7.3".** "Every line of version 7 that is not in 7.3 is the usage comment, the header format and the loop over the first-level tasks." My comparison finds seven such lines [tested: `src_checks.py`]: the usage comment (line 46 of version 7), the header (1258), the two lines of the loop (1289, 1290), and three more: the two last lines of the log (1328, 1329: 7.3 writes "shard" or "piece" and a sentence on pieces) and `fclose(flog);` (1332: 7.3 also closes the task file). No arithmetic in any of them; the conclusion stands.
2. **12.2, option `listmod` for `listmode`.** The row "silent: ignored; header `listmode=0`; a threshold run" holds for the command the solvers ran, which has no `topclose` (`run_deg1.sh` line 88). With the options of run K, which include `topclose closednodes`, the engine refuses: FATAL "pattern rules and topcount need listmode (or plant)" [tested]. So this misspelling cannot turn a job of run K into a threshold run unnoticed.
3. **12.1 item 1 (S7).** Three additions, all from Section 1.2: the outcome needs no changed file (a read error is enough, and cuts cleanly at any byte); a short reading in only some jobs is refused by the equality of the headers; and line 770 of the engine is a partial stop for an incomplete list.
4. **12.3, row "`N4=` and `m=` of the root line of root r".** "In the order of the list": the engine numbers the roots after sorting the list (line 1105). The statement is right because every list file is already in that order [computed for the eleven list files]. The `stab=` of the root line can be compared as well (with the fourth column of the list), and agrees in every root line that has it.
5. **2.4, node test, "105 bits (40 blocks)".** With exact integers at the guards (tau_den 4096, 40 blocks, the bound N4 < 2^34 of 2.3) I get 105 bits for Gamma = 589/2, 104 for 224 and 290, and 106 for Gamma = 832/3, which the engine admits and no run uses [recount: output in Section 5]. The limit is 127.
6. **2.2, the fields of a list line.** "A 64-bit value N4, two integers that are not used, a count that is printed only, and a string": in the order of the file the fields are N4, the block count m (stored, printed in the root line), the orbit size and the stabiliser order (both read and not used), and the string [read: lines 1103, 1104, 1367].

## 4. What I did not check

- Sections 7, 7.1, 8 to 11; every level-4 program, list build and Claim C1 (not in my scope).
- The instrumented copy (2.7) and the "measured" column of 2.4 that comes from it; the tables of 128-bit sizes beyond `kExceeds` and `exceeds`.
- The break tests T2 (17, 16, 30 blocks), T3, T4, T6 to T8; the tests of engine versions 7, 5, 3 (`run_deg4.sh`); the thread counts; H1 to H3 and H6 to H8 of the chain; the Python scripts on empty input.
- The cells of the table of Section 3 other than the node counts of K and J.
- Whether a run of K on a shortened list would record the same orbits at all 1,307 roots with leaves: three roots were tested (1.5). With the whole list these roots took 38 hours of 4-thread jobs in copy 1 (the sum of their `time=` fields); I have not asked for such a run, because the answer to (d) does not depend on it.
- The line of the central acceptance of run K with my expected file ("missing 0, new 0") I did not look up; the equality of the two sets I recomputed.

## 5. Files

`structure/solvers-integer-ranges-reading.zip`: my scripts and their outputs. Paths of my machine are at the head of each script: `/home/factory-user/work/runK/tree/solvers-code-v7` is the tree of run K unpacked from the published packages (its `HASHES.txt` has 90 lines), the first argument of the Python scripts is the root of the shared folder.

| file | what |
|---|---|
| `eio.c` | the library of the test of 1.2 |
| `s7_own_test.sh`, `s7_r0.out`, `s7_rest.out` | the test of 1.2 |
| `logs_vs_list.py`, `logs_vs_list.out`, `logs_vs_list.tsv` | 1.4: every engine log of `solvers/runs/` against its list file |
| `kj_cover.py`, `kj_cover.out`; `fields_check.py`, `fields_check.out` | 1.4: coverage, sums, tasks, copies, control job, records for K and J |
| `listline_check.py`, `listline_check.out` | 1.4: the line of list statistics |
| `sensK_test.sh`, `sensK_test.out`, `sensK_orbits.sh`, `sensK_orbits.out`; `sens_test.sh`, `sens_test.out` | 1.5: single roots with shortened lists |
| `src_checks.py`, `src_checks.out` | Sections 2.5 and 3 of the audit: floating-point scan, blocks verbatim in the versions, version 7 against 7.3 |
| `sec456_checks.py`, `sec456_checks.out` | Sections 4, 5, 6 of the audit: lists, orbit programs, scripts |
| `spot_tests.sh`, `spot_tests.out`; `orb_tests.sh`, `orb_tests.out` | the repeated tests of `d5glue` 7.3 and `d5orbits_stream` |
| `extra_checks.py`, `extra_checks.out` | the meta files of run K; `consistent` and `capOf` in the versions; root lines with `stab=` |
| `hyp2.cpp`, `hyp2_example.sh`, `hyp2_example.out` | 1.5: the 31 hyperplane values of the leaves of two runs |
| `bits_recount.py`, `bits_recount.out` | Remark 5 |
| `README.txt` | this table, with the sha256 of each file |
