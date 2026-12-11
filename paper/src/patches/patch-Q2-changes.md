# patch-Q2: version 2 of the solvers agent's audit of its own programs, worked into the paper

Written by the sub-agent "Patch Q2: solvers audit v2" of the reductions agent, 19 November 2026.

- Patch: `/home/factory-user/work/hats/audit/patch-Q2.py` (strict format: one header comment, the function `rep`, then 91 calls of `rep`; one of them with count 2).
- Base: `/tmp/paper-base3` (not changed). The working copy of the paper was not touched.
- Replacements by file: `checks/aJ-tpl-1.tex` 23, `checks/aJ-tpl-2.tex` 13, `checks/aJ-tpl-3.tex` 2, `aC-search.tex` 24, `aB-inputs.tex` 10, `s7-claims.tex` 12, `s9-status.tex` 2, `aB-notes.md` 4, `checks/paper_sources.txt` 1 (one new row, for the second reading of the literature agent; the row of `solvers/integer-ranges.md` exists and the generator fills size and sha256). No change of `aC-notes.md` (no note became wrong).
- Test (run by me): the patch applied to a fresh copy of the base ends with exit status 0; `python3 checks/gen_aJ.py` exit 0; `python3 checks/gen_aJ_docs.py` exit 0; `tectonic --keep-logs main.tex` exit 0; `main.log`: 371 pages, 0 lines with "Overfull", 0 lines with "undefined". The generators report 735 manifest lines, 387 members and 116 rows of documents. The base, generated and built in the same way: 360 pages, 0, 0. The patch file has no character outside ASCII and no double hyphen.
- Sources read (sha256 recomputed by me on 19 November 2026):
  - `solvers/integer-ranges.md`, version 2: 96,204 bytes, 611055d3703387237161ebe6c5532cb144c6194879cf77e874a210bd922b01b1.
  - `solvers/integer-ranges-files-2.zip`: 46,324 bytes, f27371b834a4805a88f6dd2f6b1285914e6260f83e746db313e2aaefd93cb685 (22 members).
  - `solvers/integer-ranges-files.zip`: 46,759 bytes, 3eaff5d4031c759b545b68b4baddedad587b62b80b9c8bde440e34d4398fca2c.
  - `solvers/c1-d4search-rerun.zip`: 367,548 bytes, cc5dc9819494f2814074baa4461d8e536f65bbc75e70dcf1f9dc3562cd516198 (110 entries, 107 files).
  - `solvers/runs/d5_tau4740_1_f4740_1_g589_2_list_run2_orchestrator.zip`: 769,607 bytes, bc21189e8f58cf9f42ac9e6afd3c42a520ed8aab5f615aea9117cf305dd2076d (64 members).
  - `STATUS-log-continued.md`, entry "2026-11-19 (00:26 UTC, clock)", item (4). Read in the state 08e3704e767758fa0f60dc84628a5bcab1f3b655efe857d4caa355114169a5e2 (184,304 bytes). The file was closed by the orchestrator at 00:47 UTC and is now 0373aa1f2cb253d0cba52706af6798ae05339319cac48ab25b063c92dfcba1ae (194,436 bytes); the sentences of the entry that I quote are in it unchanged (checked).
  - `STATUS.md`, version 345 (892a47ad3943f8caf0b4528771306139f3f61afe1f98cff0f442fdcca0446841), row 46, caveat (xi), item (e). The board has changed since (it is now 8da1f320b8e403e763f035ba55fe403399bc07f5ba42c079962d041a657e2369); I did not read the later version.
  - `literature/solvers-integer-ranges-level4-reading.md`: 9,521 bytes, 780a0f41c4ed77ff43452cde9fb07e048add4586d980b4e8749e6cd45ab29216; `literature/solvers-integer-ranges-level4-reading-tests.zip`: 38,777 bytes, d12f330aebab6b305321f215495d13b107ca632448a5ddd307e9ef3a6b371d29; `STATUS-log-3.md`, entry "2026-11-19 (01:05 UTC, clock)", item (2) (the file is being extended; when I read it its sha256 was c42397306865322af701c94e869683f430ea973ad9e6289fe8c8cc17f308ce66). See the first block of Section 1.
  - `solvers/lists/d4_list_f4750.zip`: the first lines of its 16 shard logs.
  - `solvers/README.md` (412e642e3ae14bd75a7ec4764f85e2662c936969962cfe1ec08d8aadde935462), lines 64 and 139; `paper/source-errata.md`, version 6 (a9b4e2b19cd468dfce152bf69b2b906a69f4390050a18368d1bc7fa9c994eb42).

Labels used in this file: "read by me" means that I opened the file and found the value; "rerun by me" means that I ran the program; "by the audit" means a statement of the author of the programs (the solvers agent) in `solvers/integer-ranges.md`, version 2, that I did not check further than stated; "by the reading" or "by the reader" means a statement of the literature agent in its second reading, a check by a second agent that I did not repeat.

## 1. GAPS AND CONTRADICTIONS

**A source that appeared while this patch was being finished, and what was done with it.** At 01:02 UTC on 19 November 2026 the literature agent published a second reading of the level-4 part of version 2 of the audit: `literature/solvers-integer-ranges-level4-reading.md` (9,521 bytes, sha256 780a0f41c4ed77ff43452cde9fb07e048add4586d980b4e8749e6cd45ab29216, recomputed by me), with `literature/solvers-integer-ranges-level4-reading-tests.zip` (38,777 bytes, sha256 d12f330aebab6b305321f215495d13b107ca632448a5ddd307e9ef3a6b371d29, recomputed; unpacked by me, 34 files, not read). The orchestrator logged it at 01:05 UTC (`STATUS-log-3.md`). It is a check by a second agent of Sections 7 and 7.1 of the audit, of the places S9 to S11 and of the list builds. It does not cover the level-5 engine. My patch was finished and tested before it appeared (87 replacements, 369 pages). The reading made the following sentences false or incomplete:

- "we found no report of a second agent on the rerun or on its logs" ([GAP 2] of Appendix B, R61);
- "a report of a second agent on that rerun, and a reading of the integer ranges of its program by a second agent", listed as not covered (Claim C1, R69);
- "examined by their author only" (Claim C3, R71), and in the base, directly before it, "the solvers agent's builder was not read by the literature agent";
- "no second agent has repeated one" (the tests; Appendix C, R46);
- "the structure agent is to read it against the source", where the sentence stands at the programs of level 4 (R11, R62; R79 for the item of Section 9);
- "each found by the author of the programs and none by a second agent" (R63; still true of who found the places, but the second agent found one of them wider);
- in the base, Appendix B: "It states that it did not read the source of `d4search`" (true of the earlier statement of the literature agent; now qualified, R91).

I changed these sentences and worked in what the reading says at the places where the patch speaks of the same things: R2, R5, R11, R12, R46, R55, R57, R61 to R66, R69, R71, R79, R80, and four new replacements R88 to R91. Every statement taken from the reading is marked as a check by a second agent (the literature agent) whose tests I did not repeat. **Two findings of the reading go beyond the audit and contradict it. The patch states both, each with its source; neither is repaired silently.**

- (i) **The build of the solvers agent at the floor 4750 was not made by the published `d4search`.** By the reading, the first line of its 16 shard logs has no field `coupled=`, which the published source always prints. Read by me in `solvers/lists/d4_list_f4750.zip`: each of the 16 first lines is "floor 4750/1, 3806 roots, pairfree=1 kernel=1 rank2=1 direct>=20 lpb=21..23 jlo=4", and the string "coupled=" occurs in none of the 17 log files of the archive. The orchestrator found the same and found the field in every first line of the three other builds (status log, 01:05 UTC). The audit treats this build as one of the builds of the program that it read (its Sections 7, 12.3 and 13) and does not mention the difference. In the words of the reader: "the audit's reading of the source does not cover this build". The orbit file of that build is the list of the floor 4750 of the paper (the input of the searches of Claim C2, one of the five lists of Claim C3). What stands for the list, by the reader: it is byte for byte the pair-free part of the reader's own list of that floor and the first 1,972 lines of the build at 4740, and the reader ran one shard of 16 again with the published program ("every line equal but the first"). The patch states this in Appendix J (Claim C3, R12, R88), in Appendix B (R63, R64) and in "Not covered" of Claim C3 (R71).
- (ii) **Place S11 is wider than the audit says.** The audit: "A table cut by a page or more ends in a crash; a table cut by less than a page is read with zeros at its end, without a message." The reader: for several of the smaller tables a cut file gives exit status 0 and the usual summary line with fewer leaves or none (at the floor 4787, where 388 leaves are right: 364 in one test, 0 in others), with the roots and tasks of the reference. So the comparison of the tasks and roots of the shard logs cannot show a damaged table; the equality of the lists can. The patch now gives the audit's sentence as the report of the author and the wider finding as the reader's (R12, R46, R63, R71).

A third contradiction between the two documents is not in the paper: the audit says of `d3table.cpp`, `d3orbits.cpp` and `osctab.cpp` "no input data" (its Section 7); by the reading `d3orbits` reads the file `d3_top.bin`. The base says "reads no input" of the table program only, which is right. R5 adds what the reader found for `d3orbits` and `d3table`.

**Not worked in** (Section 5, item A7): the reader's two further points on degenerate inputs (`d4canon` copies the value and the block count from the leaf line; `d4search` reads `jlo=` without a range check); the errata rows that follow from the reading (proposed in Section 4); changes in files outside my list. Working the reading into the paper was not part of my order. I did what keeps the sentences of the patch true and what its two findings require at the places that the patch touches.

**The other points.** I found no contradiction in a number between version 2 of the audit, its stored outputs, the logs of the three archives, the entry of 00:26 UTC of the status log, the second reading and the numbers that the base already printed. The following points are gaps, contradictions inside the base, or contradictions that the patch creates with a file that I may not edit. None was repaired silently.

1. **A contradiction that the patch creates with a file outside my list (`checks/aJ-tpl-5.tex`).** Replacement R20 gives the time of list run 2 of Claim C4 from its 16 meta files (12 November, 05:36:24 to 06:04:19; the 16 differences add up to 1,675 s, 0.47 machine-hours; read and added up by me). Line 20 of `checks/aJ-tpl-5.tex` (the row of Claim C4 in the table of machine time) still says "list run 2: not stated", and the sums of that template and of `s10-repro.tex`, line 9 (1.48 machine-hours for Claim C4; about 224.6 in all) do not contain the 0.47. The sums are worded as sums of "the machine time that the documents state", and no document states this time (the paragraph of R20 says so: the document on the engine does not state it), so the sums are not wrong; the cell "not stated" is now incomplete. This is for the main agent (Section 5, item A4).

2. **A contradiction inside the base, removed by the patch.** `checks/aJ-tpl-1.tex`, Claim C4, said in its table of files that the archive of list run 2 is "in the folder since 18 November", and in the last sentence of the paragraph on the stored logs "For list run 2 no record is stored". The second sentence was wrong. R18 replaces it by what the record is.

3. **A wrong statement that the base had taken over from version 1 of the audit, in three places.** Version 1 named the list builds as the runs of the solvers agent's program for Claim C1. The base repeated this in `checks/aJ-tpl-1.tex` (Claim C1, "Second program"), in `aB-inputs.tex` (Section on max H_4, item "The second program") and in `s7-claims.tex` (Claim C1, part (c)). Version 2 withdraws it (Section 10, correction 4). The patch corrects the three places and says in two of them that an earlier state of the appendix had said so (R3, R60); in `s7-claims.tex` the sentence is corrected without a remark on the earlier state (R68). The numbers that followed the wrong sentence (the best leaf of the builds has the value 4788) stay; they are now worded as what the logs of the list builds show for pair-free partitions.

4. **The premise of order (b) does not hold for the base.** The base nowhere said that Claim C9 uses no program of the solvers agent. `aC-search.tex` (provenance of the Computation of the table phi) and `checks/aJ-tpl-3.tex` (Claim C9) already named `osctab.cpp` of the solvers agent as the producer. The wrong sentence was in version 1 of the audit only. So there was no sentence to withdraw; the patch adds the correction of the audit, the rerun of the producer and the role of each party (R35 to R37, R42, R78).

5. **Dates of the audit's work.** The head of the audit dates version 2 to 19 November. The outputs carry: `c1.out` the date 2026-11-18T23:24Z in its head, `c1c.out` 2026-11-19T00:10Z (both read by me); `tables/tables.out` times of day only (23:45 to 23:48), no date, and the audit dates the rebuild of the tables to 18 November; the outputs of `solvers/integer-ranges-files-2.zip` carry no date of the run at all. I therefore wrote "for version 2 of its report (19 November)" for the comparisons of that archive and "on 18 and 19 November" for the rerun of Claim C1, and "of 18 November" for the rebuild of the tables with the audit as the source. A day of the run for `work_fields.out`, `run_list_table2.out`, `d4_work_fields.out`, `deg*.out` and `osctab.out` is in no stored field.

6. **Seconds of the reruns of Claim C1: two stored values, both quoted with their place.** The logs of `d4search` print "time 4.7 s", "time 192.4 s", "time 154.8 s" (runs A, D, E; read by me). The output `c1.out` of the script prints "seconds=5", "seconds=193", "seconds=155" for the same runs, and the table of Section 7.1 of the audit has these. Appendix J (R2) quotes the log values in quotation marks; Appendix B (R60) names `c1.out` and its values. They are two measurements of the same runs, not a contradiction.

7. **The number of threads of the reruns is in no log.** The audit says "4 threads" for the rerun. The logs of `d4search`, `d3table` and `d3orbits` print no thread count (read by me). The head of `c1.out` has "threads: 4", which the script takes from the number of processors of the machine. The patch says exactly this (R2, R5, R60) and does not state a thread count as a logged fact.

8. **"On the machine of the first runs" is a statement of the author only.** No record of 11 November exists against which the machine of the rerun could be compared. The patch gives it inside paragraphs that name the audit as their source (R2, R5, R60, R61, R67).

9. **"Three configurations" (README, line 139) is identified by no record.** `solvers/README.md`, line 139, says "exact, three configurations, matches literature agent". Version 2 of the audit identifies, for each of the 19 files of 11 November, a configuration of the published program that gives the same set of lines, and it identifies the three floors of check (iii); it does not say which three configurations line 139 means. The base had the words "(in three configurations)" in [GAP 2] of Appendix B; the restated gap (R61) no longer uses them, and the paragraph of Appendix J (R2) speaks only of the runs that the logs record. Proposed errata row 3 in Section 4 states this.

10. **The count "14 of 16" for place S10.** The audit says that `d4canon`, given a leaf line with a short string, wrote a wrong orbit and "consistency ok" in 14 of 16 runs. What I read: `deg5.out` has 10 such runs, all with "12 orbits" and "consistency ok"; `deg3_first_execution_cutstring.txt` has 3 runs, of which 2 end with FAILED and 1 with "consistency ok"; the 3 runs of `deg3.out` I did not open one by one. 10 + 1 + 3 = 14 if the three of `deg3.out` are as the audit says. The patch gives the count as the audit's.

11. **Entry 40 of the list of errata and two of its notes are now out of date** (file `checks/source-errata.src.md`, which I may not touch): they cite version 1 of the audit, speak of "ten runs", and say that a section on degenerate inputs "is announced for version 2". See Section 4 and Section 5, item A2.

12. **`s9-status.tex`, line 107, cites the sha256 of version 1 of the audit** (`\sha{c8f0231c\ldots f8c3}`) in the paragraph "The third column", which is outside the places of that file that I may edit. Version 1 is no longer in the folder. See Section 5, item A1.

13. **No second agent has reported on the level-5 part of version 2 of the audit.** At 01:15 UTC on 19 November the folder holds no reading of `solvers/integer-ranges.md` by the structure agent (the directory `structure/` has no such file; the entry of 00:30 UTC of the status log names the reading of the engine and the acceptance as the structure agent's next task, and the entry of 00:46 UTC says that the second reading is still ordered). The level-4 part has the reading of the literature agent (first block of this section). Every sentence of the patch on the audit carries "an audit by the author of the programs, not a check by a second agent"; where the base said "the structure agent is to read it against the source" that stays at the engine (R8, R28) and is restricted to the engine in the item of Section 9 (R79).

14. **What the audit quotes from the paper is an earlier state.** Section 13 of the audit quotes Appendix J from `paper/paper-src.zip` (4e91917b...0def by the audit; not checked by me). Its three quotations ("are not stated", "the documents name no log", "are not in `solvers/runs/`") are close to, and not word for word, the sentences of the base. The patch works on the sentences of the base.

15. **Pages.** The patch adds 11 pages (371 against 360). Most of it is Appendix J: the paragraph on the rerun of Claim C1, the places S7 to S11, the block on the second reading, and 39 new rows of the tables of files (5 files and 34 members).

## 2. The orders (a) to (g)

### (a) The three sentences that said that something of the solvers agent is not on record

*What the base said.* (1) `checks/aJ-tpl-1.tex`, Claim C1, "Second program": the command lines, logs, machine and time of the runs with the 832 leaves "are not stated in any document of the folder, and no log of them is stored", and the logs of a new run "were awaited when this draft was closed". (2) The same file, "The table of level 3": the solvers agent's `d3table.cpp` and `d3orbits.cpp`, "for which the documents name no log". (3) The same file, Claim C4: the check of list run 2 by the solvers agent "was outstanding when this draft was closed" (twice), "For list run 2 no record is stored", and "List run 2, on the orchestrator's machine: time not stated".

*What changed.*
- Sentence (1): R2 (the runs of 11 November are the runs of record and have no log, no command line and no record of the options, in the words of their author; what exists of them; a new paragraph "The rerun of the second program" with the fields of the logs of runs D, E and A, the orbit log, the exit status, and the statement that it is a rerun by the author, not the run of record and not a check by a second agent). R6 adds the archive and 15 of its members to the table of files.
- Sentence (2): R4 (no log of the runs of 11 November) and R5 (the logs of the rebuild: Bell number, largest value, 3920 partitions in 5 orbits, 7118 orbits, "consistency ok", exit status, the 29 table files "IDENTICAL"; a rerun by the author).
- Sentence (3): R14 and R21 (the comparison exists; it is by the author of the engine; the status log records it), R15 to R17 (list run 2 in the sentences on the header fields and on the work), R18 (what the record of list run 2 is), R19 (two members in the table of files), R20 (the time from the meta files).
- The same facts where the other files had them: `aB-inputs.tex` R59 to R61, R64, R65, R85; `s7-claims.tex` R67, R69, R72, R73; `aC-search.tex` R43, R44, R51, R53, R58; `aB-notes.md` R81 to R84.

*What was left, and why.*
- The mark **[GAP 2]** of Appendix B stays (R61 restates it). Reason: the runs of record still have no stored log; the logs that exist are of a rerun by the author of the program, on the same machine and with the same tables of level 3; the second agent that reported on the rerun (the literature agent) ran three other runs of it again and did not run the configurations with the 832 leaves.
- "Not covered" of Claim C1 in `s7-claims.tex` still lists the missing log of the runs of record (R69), for the same reason.
- The sentence that the third run at 4760 is not among the stored logs stays (it is true; R44 keeps it).
- `s9-status.tex` needed no change for (a): its item on the engine does not speak of these three records.
- The row of Claim C4 in `checks/aJ-tpl-5.tex` ("list run 2: not stated") is outside my list (Section 1, item 1).

### (b) Claim C9 and the program `osctab.cpp`

*What the base said.* The base named `osctab.cpp` of the solvers agent as the producer of the table phi in `aC-search.tex` and in `checks/aJ-tpl-3.tex`; `s7-claims.tex`, Claim C9, part (c), said "the table phi of the search by three agents (the solvers agent, the structure agent, Verifier 2)". It nowhere said that the claim uses no program of the solvers agent (Section 1, item 4).

*What changed.* R35 (`checks/aJ-tpl-3.tex`, the item of the Computation: the producer is the one program of the solvers agent behind this claim; version 1 of the audit had said otherwise and version 2 corrects it; the rerun of the producer by its author with the same row of minima and the same 16,935 pairs; the constant `PHI` of the four versions of the engine; who the second parties are). R36 (one member line `osctab.out`). R37 (`aC-search.tex`, provenance of the Computation). R42 (`aC-search.tex`, scope of the audit now includes the program of the table phi). R78 (`s7-claims.tex`: who is the producer and who recomputed).

*What was left, and why.* The statement of the Computation and its numbers are unchanged. The run of record of `osctab.cpp` has no stored log; the patch names `osctab.out` as the output of a rerun by the author. I found no report of another agent that says it read `osctab.cpp` (a search of the `.md` files of the other agents for "osctab" finds nothing); the second parties computed the table with programs of their own (`mosc.cpp` of the structure agent, log `logs_mosc.txt`; `mosc.cpp` of Verifier 2, log `mosc.log`; both logs read by me), and the patch says only that.

### (c) The acceptance does not compare the list (places S1 and S7)

*What the base said.* `s9-status.tex`, item on the engine: six places where a wrong input is not refused; one concerns the acceptance (a list that cannot be read from some line on is taken as a shorter list; the checker does not compare `orbits=` with the list; the author compared for ten runs). The same in `s7-claims.tex` (Claims C2, C4, C5, C7, "Not covered"), in `aC-search.tex` (table of the evidence and the paragraph on the integer ranges) and in `checks/aJ-tpl-2.tex` (Claim C5).

*What changed.* R79, R80 (`s9-status.tex`: eleven places; two concern the acceptance; an empty or cut list is searched with a complete log; in a test of the author through the scripts of run K the acceptance printed `CLOSURE ACCEPTED` on logs with `orbits=0 roots=0`; no acceptance script compares `orbits=` or `roots=` with the list; the comparison was made by the author for sixteen engine runs and four list builds; the orchestrator's own count of the list of run K, 30,179 lines). `s7-claims.tex` R70, R74, R75, R77. `aC-search.tex` R38, R40, R44, R46, R47. `checks/aJ-tpl-2.tex` R23, R26, R27, R29, R32. `checks/aJ-tpl-1.tex` R9, R10, R15 to R17.

*What was left, and why.* The text of place S1 in `aC-search.tex` is unchanged; the new item S7 refers to it. The sentence "the structure agent is to read it against the source" stays at the engine (Section 1, item 13). I did not write that the comparison "closes" the gap: it is a comparison by the author of the engine with programs of its own, and no acceptance script makes it. The one independent fact is the orchestrator's count of the list of run K, and the patch names it as such.

### (d) The new places S7 to S11

*What the base said.* `aC-search.tex`: a paragraph "Not in version 1" (a section on degenerate options and inputs is ordered and not there). `checks/aJ-tpl-2.tex`: "Awaited: a section on degenerate options and inputs ... announced for version 2 of the report". `s7-claims.tex`, Claim C5: a part of the report on degenerate options and inputs is outstanding.

*What changed.* R46 (`aC-search.tex`: the paragraph "Degenerate options and inputs" with an item for each of S7 to S11: what the program does, in which test, which stored field of the runs excludes it, and that the author found it). R29 (`checks/aJ-tpl-2.tex`: S7, S8, S9 for run K, with the fields of its logs; a pointer for S10 and S11). R12 (`checks/aJ-tpl-1.tex`, Claim C3: S9, S10, S11 for the list builder, with the fields of the four builds). R10, R18, R34 (the engine versions 3, 5 and 7). `aB-inputs.tex` R63, R64. `s7-claims.tex` R71, R76. `s9-status.tex` R80 (the count eleven). For the places S9 to S11 the patch also gives what the second reading of the literature agent found (R12, R46, R63, R71; see the last subsection of this section).

*What was left, and why.* The places S2 to S6 are unchanged. The proposals of the author for corrected programs (Section 12.4 of the audit) are not in the paper; they are proposals for the errata list (Section 4 below).

### (e) Proposals for the list of errata

Not patched: `checks/source-errata.src.md` is outside my list. The rows are in Section 4. In the paper, the content of correction 6 of the audit (what "without reductions" means; the three floors and the counts of check (iii)) is stated in R2, R59, R60 and R67, each with the audit and the logs of the rerun as source.

### (f) Version, sections, hashes and tables of files

*What the base said.* Every citation of the audit was of "version 1", with the sha256 c8f0231c...f8c3 in three places of the text of my files (`aB-inputs.tex`, twice; `aC-search.tex`, once), and the table of sources of Appendix C had the row of version 1 (48,931 bytes).

*What changed.* Every citation of the audit that states a present fact now names version 2 with the sections of version 2 (checked for each place: Sections 0 to 11 keep their numbers; 7.1, 12 and 13 are new): R1, R7, R8, R11, R13, R15, R22, R23, R25, R28, R30, R31, R39, R41, R48, R49, R50 (two occurrences), R52, R54, R62, R65, R66, R79, R86, R87. The table of sources of Appendix C: R55 to R58 (the row of version 2; new rows for the second archive, the archive of the rerun and the archive of list run 2). Tables of files of Appendix J: R6 (1 F line and 15 M lines), R19 (2 M lines), R24 (5 M lines for the first archive; 1 F line and 10 M lines for the second), R36 (1 M line), R88 (1 F line and 1 M line for the build at 4750), R89 (2 F lines for the second reading). `checks/paper_sources.txt`: R90 (one row).

*What was left, and why.* The mentions of version 1 of the audit that stay are statements about the past: that version 1 had named the list builds as the runs of Claim C1 (R3, R60) and had said that Claim C9 uses no program of its author (R35, R37); that the comparison of the logs with the lists was made for version 1 and again for version 2, with the output of each (R26, R44); that the paragraph of Appendix C was first written from version 1, with its bytes and sha256, and that version 1 is no longer in the folder (R48); and the description of the first archive as the archive of version 1 (R24, R56). After the patch the sha256 of version 1 occurs twice in my files (R48, R60), both times as the hash of the earlier version. Citations of other documents in their version 1 are not concerned.

### (g) The author's corrections 4 to 6 (Section 10 of the audit)

*What the base said.* Corrections 1 to 3 were in the base (provenance paragraph of `aC-search.tex`: "three earlier statements"). Corrections 4 to 6 are new in version 2.

*What changed.* Correction 4 (the runs of Claim C1 were misnamed): R3, R60, R68. Correction 5 (Claim C9): R35, R37, R78. Correction 6 (the README's "Checks done"): its content is in R2, R59, R60, R67; the README is a frozen source and is not changed; rows for the errata list are in Section 4. R48 changes the provenance paragraph to "six earlier statements" and names the three new ones.

*What was left, and why.* Nothing of Section 10 is left out.

### Beyond the orders: the second reading of the literature agent

*What the base said.* Nothing; the reading is of 19 November, 01:02 UTC. The base said in `s7-claims.tex` (Claim C3) that the solvers agent's builder "was not read by the literature agent", and in `aB-inputs.tex` that the literature agent "did not read the source of `d4search`".

*What changed.* `checks/aJ-tpl-1.tex`: R2 (three runs of the rerun run again by the reader; the runs A to P not), R5 (the tables written again by the reader), R11 (who read the level-4 part), R12 (a block "The second reading" at the end of the paragraph of Claim C3: what the reader read, counted and ran; the two findings; what it did not check), R88 and R89 (table of files of Claim C3: the archive of the build at 4750 with one log; the reading and its archive). `aC-search.tex`: R46 (who repeated which tests; S9, S10 confirmed; S11 wider), R55, R57 (one more row in the table of sources). `aB-inputs.tex`: R61 ([GAP 2]), R62, R63 (a block "Second reading"), R64, R65, R66, R91. `s7-claims.tex`: R69 (Claim C1), R71 (Claim C3). `s9-status.tex`: R79, R80. `checks/paper_sources.txt`: R90 (one row).

*What was left, and why.* Section 1, block "A source that appeared", last paragraph. The statements of Claims C1 and C3 are unchanged. The mark [GAP 2] stays: the reader did not run the configurations with the 832 leaves.

## 3. Every replacement, in the order of the patch

The patch applies them in this order. "Old" and "New" are the strings of the patch in full (a leading or trailing line break of a string is not shown). "Source" names the place of every new fact.

### R1. `checks/aJ-tpl-1.tex`: Section J, Claim C1, line "Sources of the figures"

**Old:**

```
version 1, Sections 0 and 7, with the output \texttt{d4\_maxima.out} in \path{solvers/integer-ranges-files.zip} (Table~\ref{tab:J:C5}).
```

**New:**

```
version 2, Sections 0, 7, 7.1, 10 and 12.3, with the output \texttt{d4\_maxima.out} in \path{solvers/integer-ranges-files.zip} (Table~\ref{tab:J:C5}) and with the logs and outputs of \path{solvers/c1-d4search-rerun.zip} (Table~\ref{tab:J:C1}).
```

**Source of the new facts:** (f) The sections of version 2 that the section now uses: 0 (result), 7 (level-4 programs), 7.1 (runs of 11 November, rerun, tables), 10 (corrections 4 and 6), 12.3 (Claim C1: no field to read). Archive: `solvers/c1-d4search-rerun.zip`, sha256 cc5dc981...6198, recomputed.

### R2. `checks/aJ-tpl-1.tex`: Claim C1, paragraph "Second program": the sentence on the missing command lines and logs (first of the three sentences of order (a))

**Old:**

```
The command lines, the logs, the machine and the time of the runs of that sentence are not stated in any document of the folder, and no log of them is stored; a stored record with the 832 optimal leaves or with the three configurations is not in the folder. By a message of 18 November 2026 passed on by the orchestrator, the solvers agent is running the three configurations again with the output kept and will publish the logs; they were awaited when this draft was closed.
```

**New:**

```
The runs of that sentence were made on 11 November; they are the runs of record. For them no log, no command line and no record of the options is stored; in the words of their author, ``No log, no command line, no record of the options'' (\path{solvers/integer-ranges.md}, version 2, Section 7.1). What exists of them are 19 leaf and orbit files with their modification times, in the directory \texttt{old/} of \path{solvers/c1-d4search-rerun.zip}; by its member \texttt{old/MTIMES.txt} the file with the 832 leaves is \path{d4_f4787_npf_nok.txt}, written on 11 November at 22:52:51.

\paragraph{The rerun of the second program} (\path{solvers/integer-ranges.md}, version 2, Section 7.1; the logs and outputs named here are members of \path{solvers/c1-d4search-rerun.zip}, Table~\ref{tab:J:C1}, and were read for this appendix). The author of the program repeated the runs on 18 and 19 November, on the machine of the first runs, with the published source and with every log kept; the sha256 of the source in the head of the output \texttt{c1.out} is that of the member of Table~\ref{tab:J:C1}. This is a rerun by the author of the program. It is not the run of record, and it is not a check by a second agent. The command of every run, by the file \texttt{README.txt} of the archive, is \texttt{d4search DATA FLOOR 1 OUT.txt [options]}; the options \texttt{nopairfree}, \texttt{nokernel} and \texttt{norank2} switch off the rules R1, R4 and R2$'$. The log of a run states in its first line the floor, the number of roots and the three switches (\texttt{pairfree=}, \texttt{kernel=}, \texttt{rank2=}), in its summary line the tasks, the roots, the nodes, the ``exactly scored leaves'' (the complete partitions that were evaluated), the ``leaves above floor'' and the time, and in a further line the best leaf. The exit status and the seconds of each run are in the outputs \texttt{c1.out}, \texttt{c1b.out} and \texttt{c1c.out} of the three scripts. Run D (floor 4787, the three rules off): 93 roots, 4{,}024 tasks, 481{,}162{,}534 nodes, 1{,}306{,}532 leaves scored, 832 leaves above the floor, ``time 192.4 s'', \texttt{exit=0}. Run E (floor 4788, the three rules off): 93 roots, 4{,}024 tasks, 376{,}326{,}412 nodes, 925{,}586 leaves scored, 0 leaves above the floor, ``time 154.8 s'', \texttt{exit=0}. Run A (floor 4787, the three rules on): 539 roots, 23{,}760 tasks, 18{,}006{,}610 nodes, 337{,}782 leaves scored, 388 leaves above the floor, ``time 4.7 s'', \texttt{exit=0}. In each of the three logs the best leaf scored has \texttt{N4 = 11475615744}, that is 4788. For the 832 leaves of run D the log of the orbit program \texttt{d4canon} ends with ``total: 11 orbits, 250880 labelled partitions (from 832 input leaves); consistency ok'', and by \texttt{c1.out} and \texttt{c1c.out} its orbit file is, byte for byte, the first 11 lines of the published list of the floor 4760. Runs D and E together are the statement of the sentence quoted above for the three rules off. By \texttt{c1.out} the 832 lines of run D are the same set of lines as the file of 11 November with 832 lines (``SAME SET''); by the report every one of the 19 files of 11 November is reproduced, as a set of lines, by the published program in one of the configurations of the rerun. The logs of \texttt{d4search} do not print the number of threads; the head of \texttt{c1.out} states ``threads: 4'', which the script takes from the number of processors of the machine. No acceptance script reads these logs. The sentence quoted above says ``without reductions''; by the report (Section 10, correction 6) this means without the rules R1, R4 and R2$'$: the choice of the root (rule R2) and the bounds are on in every run. The same list of checks of the documentation names ``leaf counts at three floors equal to the literature agent's independent enumerator'' and gives neither the floors nor the counts. By the rerun they are the floors 4820, 4804 and 4788 (the parameters 40, 56 and 72 of \texttt{d4bb}), with the frame bound alone and the three rules off (runs Q, S and U): 13, 14 and 93 roots and 6{,}728, 530{,}680 and 16{,}671{,}664 leaves scored, none above the floor. These are the numbers of roots and of leaves of the three logs of \texttt{d4bb} in the paragraph ``Fields of the stored logs'' above. In the words of the report this is ``a comparison of counts made with knowledge of the other program's numbers, not a blind one''; the two programs count nodes differently, so that their node counts cannot be compared. On 19 November the literature agent, the author of \texttt{d4bb}, ran the runs Q, S and U again on its machine and found the numbers of their logs; it did not run the runs A to P of the rerun, among them the runs D and E (\path{literature/solvers-integer-ranges-level4-reading.md}, Sections 1 and 5, Table~\ref{tab:J:C3}; a check by a second agent of these three runs, not repeated for this appendix).
```

**Source of the new facts:** (a), (e), (g). Quote "No log, no command line, no record of the options": `solvers/integer-ranges.md`, version 2, Section 7.1, paragraph "What exists of 11 November". 19 files and the file of 832 lines with its time: member `old/MTIMES.txt` of `solvers/c1-d4search-rerun.zip` (line of `d4_f4787_npf_nok.txt`: 2026-11-11T22:52:51.633Z, 832 lines). Command and options: member `README.txt`. Fields and values of runs D, E, A: members `new/D_noreductions.log`, `new/E_noreductions_4788.log`, `new/A_default.log` (first line; line "shard 0/1 of ... tasks; ... roots, nodes, exactly scored leaves, leaves above floor, time"; line "best exactly scored leaf: N4 = 11475615744"), opened by me. `exit=0` and source sha256 6337561d...: member `c1.out`. d4canon line: member `new/D_noreductions.orbits.log`. Orbit file = first 11 lines of the published list: `c1.out`, last line ("same representatives as A_default.orbits: yes", all four orbit files sha256 9edc075c...) and `c1c.out`, part 3 (line D_noreductions: "IDENTICAL"). "SAME SET": `c1.out`, line "D_noreductions.txt (832 lines) against d4_f4787_npf_nok.txt". "every file is reproduced": the report, Section 7.1. "threads: 4" from `nproc`: head of `c1.out` and line 8 of member `run_c1.sh`. "without reductions": the report, Section 7.1 and Section 10, correction 6 (a). Check (iii): the report, Section 7.1, table of the floors 4820, 4804, 4788 and Section 10, correction 6 (b); values in members `new/Q_4820_framebound.log`, `new/S_4804_framebound.log`, `new/U_4788_framebound.log` (opened); the d4bb numbers are those already printed in the paragraph "Fields of the stored logs" of BASE (13, 14, 93 roots; 6,728, 530,680, 16,671,664 leaves). Quote "a comparison of counts made with knowledge ...": the report, Section 7.1, last sentence of the paragraph on check (iii). Second reading: `literature/solvers-integer-ranges-level4-reading.md` (literature agent, 19 November 2026, 01:02 UTC; 9,521 bytes, sha256 780a0f41c4ed77ff43452cde9fb07e048add4586d980b4e8749e6cd45ab29216, recomputed; opened by me; its tests not repeated by me), Section 1 ("I ran the audit's Q, S, U again: the numbers of its logs [tested]") and Section 5 ("Not checked: ... Runs A to P of Section 7.1").

### R3. `checks/aJ-tpl-1.tex`: Claim C1, paragraph "Second program": the sentence that named the list builds as the runs of the claim (taken over from version 1 of the audit; corrected by its version 2)

**Old:**

```
In its report on the integer ranges of its programs (\path{solvers/integer-ranges.md}, Section 7; an audit by the author of the programs, not a check by a second agent) the solvers agent names, as the runs of this program for the claim, its two list builds of Section~\ref{sec:J:C3}, whose logs are stored. It states, as measured from these logs, that the best leaf
```

**New:**

```
\paragraph{The list builds are not the runs of this claim.} Version 1 of the report of the solvers agent on the integer ranges of its programs named, as the runs of this program for the claim, its list builds of Section~\ref{sec:J:C3}, and an earlier state of this appendix took that over. Version 2 withdraws it (\path{solvers/integer-ranges.md}, version 2, Section 10, correction 4; an audit by the author of the programs, not a check by a second agent): the builds treat pair-free partitions only, with every reduction, and belong to Claim~\ref{C:d4}. Their logs are stored. What they show is the statement for pair-free partitions. The report states, as measured from these logs, that the best leaf
```

**Source of the new facts:** (g). `solvers/integer-ranges.md`, version 2, head ("version 1 gave the list builds as the runs of C1"), Section 7, paragraph "Runs" ("For C1: not these builds. The builds treat pair-free partitions only and use every reduction"), Section 10, correction 4. The numbers that follow in the unchanged text are those of Section 7 (`d4search.cpp`) and of `d4_maxima.out`.

### R4. `checks/aJ-tpl-1.tex`: Claim C1, paragraph "The table of level 3": the clause "for which the documents name no log" (second of the three sentences of order (a))

**Old:**

```
Separately written: the solvers agent's \texttt{d3table.cpp} and \texttt{d3orbits.cpp}, for which the documents name no log; and Verifier 2's
```

**New:**

```
Separately written: the solvers agent's \texttt{d3table.cpp} and \texttt{d3orbits.cpp} (for its runs of 11 November, which made the tables that its programs used, no log is stored; the logs of a rebuild by their author are described at the end of this paragraph); and Verifier 2's
```

**Source of the new facts:** (a). `solvers/integer-ranges.md`, version 2, Section 13, point 2 ("for my d3table.cpp and d3orbits.cpp the documents name no log. The logs of a rebuild of 18 November are in the third zip") and Section 7.1, paragraph "The level-3 tables".

### R5. `checks/aJ-tpl-1.tex`: Claim C1, paragraph "The table of level 3": end of the paragraph

**Old:**

```
The table file \texttt{d3\_scores.bin} (``764 MB'') is not in the folder.
```

**New:**

```
The table file \texttt{d3\_scores.bin} (``764 MB'') is not in the folder. \emph{The rebuild of the solvers agent's tables} (\path{solvers/integer-ranges.md}, version 2, Section 7.1; a rerun by the author of the programs on 18 November, on the machine of the first runs, not a run of record and not a check by a second agent; the members \texttt{tables/d3table.log}, \texttt{tables/d3orbits.log}, \texttt{tables/tables.out} and \texttt{tables/tables2.out} of \path{solvers/c1-d4search-rerun.zip} were read for this appendix). The log of \texttt{d3table} states ``Bell(14)=190899322'', ``max N = 82944, max H\_3 = 82944/229376'', that is $\frac{81}{224}$, and the count 3920 at the largest value. The log of \texttt{d3orbits} states 5 orbits with 3920 partitions at that value and ``total orbits 7118; consistency ok''. The output \texttt{tables.out} states \texttt{exit=0} for both programs and the sha256 of the two sources, which are those of the members of Table~\ref{tab:J:C1}; for each of the 29 table files that \texttt{d4search} reads, for \texttt{d3\_orbits.txt} and for \texttt{d3\_hist.txt} it states ``rebuilt today: IDENTICAL'' against the file of 11 November, and for the 29 table files a size of 2 or 4 bytes times a Bell number. The file \texttt{d3\_top.bin}, which only \texttt{d3orbits} reads, differs as a file; by \texttt{tables2.out} it holds the same 17{,}096{,}122 records in another order. The two logs do not print the number of threads, and no acceptance script reads them. On 19 November the literature agent wrote the tables on its machine with the published \texttt{d3table} and \texttt{d3orbits}: by its report the 29 tables, \texttt{d3\_orbits.txt} and \texttt{d3\_hist.txt} have the sha256 values of \texttt{tables.out}, and the table of the values equals its own table of level 3 of 11 November in all 190{,}899{,}322 values (\path{literature/solvers-integer-ranges-level4-reading.md}, Section 1; a check by a second agent, not repeated for this appendix). By the same report (its Section 4, tests of the reader) \texttt{d3orbits} prints ``consistency ok'' with exit status 0 on an empty file \texttt{d3\_top.bin}, and \texttt{d3table} does not check that its writes succeeded.
```

**Source of the new facts:** (a). Members `tables/d3table.log` (lines 1, 4, 5), `tables/d3orbits.log` (line 3 and last line), `tables/tables.out` (lines "d3table exit=0", "d3orbits exit=0", "sources: d3table.cpp 6392d3ff..., d3orbits.cpp c4edcaa0...", 29 lines d3_pmax_*, d3_fc_*, d3_leaf.u16 with "IDENTICAL" and "expected ...: yes", d3_orbits.txt and d3_hist.txt "IDENTICAL", d3_top.bin "DIFFERENT"), `tables/tables2.out` ("17096122 records", "SAME RECORDS IN ANOTHER ORDER"), all opened by me. That the two source hashes are those of `solvers/solvers-code.zip :: src/d3table.cpp, src/d3orbits.cpp` (rows of Table J.C1): computed by me from the archive. 82944/229376 = 81/224: 229376 = 224 * 1024, 82944 = 81 * 1024. That only d3orbits reads d3_top.bin: the report, Section 7.1. Second reading: `literature/solvers-integer-ranges-level4-reading.md` (literature agent, 19 November 2026, 01:02 UTC; 9,521 bytes, sha256 780a0f41c4ed77ff43452cde9fb07e048add4586d980b4e8749e6cd45ab29216, recomputed; opened by me; its tests not repeated by me), Section 1, item "The tables" ("the 29 tables, d3_orbits.txt and d3_hist.txt have the sha256 of the audit's tables.out"; "d3_leaf.u16 equals my own level-3 table of 11 November in all 190,899,322 values"), and Section 4 (first and second item).

### R6. `checks/aJ-tpl-1.tex`: Claim C1, table of files (%%TABLE C1): new F line and 15 M lines after the row of `src/d3orbits.cpp`

**Old:**

```
M solvers/solvers-code.zip :: src/d3orbits.cpp | its orbit program of level 3
```

**New:**

```
M solvers/solvers-code.zip :: src/d3orbits.cpp | its orbit program of level 3
F solvers/c1-d4search-rerun.zip | the solvers agent's rerun of 18 and 19 November of its runs for this claim, with what exists of the runs of 11 November
M solvers/c1-d4search-rerun.zip :: README.txt | what the archive holds; the command of the runs
M solvers/c1-d4search-rerun.zip :: c1.out | output of the script of the runs A to F: exit status, seconds, comparison with the files of 11 November
M solvers/c1-d4search-rerun.zip :: c1c.out | output of the script of the runs N to U; the orbits of 24 leaf files against the published list
M solvers/c1-d4search-rerun.zip :: new/A_default.log | log of run A (floor 4787, the rules R1, R4, R2$'$ on)
M solvers/c1-d4search-rerun.zip :: new/D_noreductions.log | log of run D (floor 4787, the three rules off)
M solvers/c1-d4search-rerun.zip :: new/D_noreductions.orbits.log | log of the orbit program on the 832 leaves of run D
M solvers/c1-d4search-rerun.zip :: new/E_noreductions_4788.log | log of run E (floor 4788, the three rules off)
M solvers/c1-d4search-rerun.zip :: new/Q_4820_framebound.log | log of run Q (floor 4820, frame bound alone)
M solvers/c1-d4search-rerun.zip :: new/S_4804_framebound.log | log of run S (floor 4804, frame bound alone)
M solvers/c1-d4search-rerun.zip :: new/U_4788_framebound.log | log of run U (floor 4788, frame bound alone)
M solvers/c1-d4search-rerun.zip :: old/MTIMES.txt | the 19 files of 11 November: time, bytes, lines, sha256
M solvers/c1-d4search-rerun.zip :: tables/d3table.log | log of the rebuild of the solvers agent's table of level 3
M solvers/c1-d4search-rerun.zip :: tables/d3orbits.log | log of its orbit program of level 3
M solvers/c1-d4search-rerun.zip :: tables/tables.out | comparison of the rebuilt tables with those of 11 November
M solvers/c1-d4search-rerun.zip :: tables/tables2.out | the file \texttt{d3\_top.bin} as a set of records
```

**Source of the new facts:** (f). Every member named exists in the archive (110 entries, 107 files); the generator prints size and sha256.

### R7. `checks/aJ-tpl-1.tex`: Claim C2, line "Sources of the figures"

**Old:**

```
\texttt{d5glue}, \path{solvers/integer-ranges.md}, version 1, Sections 3, 4 and 9.1.
```

**New:**

```
\texttt{d5glue}, \path{solvers/integer-ranges.md}, version 2, Sections 3, 4, 9.1 and 12, with the outputs \texttt{run\_list\_table2.out}, \texttt{work\_fields.out} and \texttt{deg4.out} in \path{solvers/integer-ranges-files-2.zip} (Table~\ref{tab:J:C5}).
```

**Source of the new facts:** (f). Sections 3 (version 3 against 7.3; S4), 4 (runs against lists), 9.1 (root inequality) keep their numbers and content in version 2; Section 12 is new.

### R8. `checks/aJ-tpl-1.tex`: Claim C2, paragraph "The stored logs and the integer ranges of d5glue, version 3": head

**Old:**

```
(\path{solvers/integer-ranges.md}, version 1, Sections 3, 4 and 9.1: an audit by the author of the program, not a check by a second agent; the structure agent is to read it against the source; the places S1 to S6 are those of Appendix~\ref{app:C}, Section~\ref{sec:C:evidence}).
```

**New:**

```
(\path{solvers/integer-ranges.md}, version 2, Sections 3, 4, 9.1 and 12: an audit by the author of the program, not a check by a second agent; the structure agent is to read it against the source; the places S1 to S11 are those of Appendix~\ref{app:C}, Section~\ref{sec:C:evidence}).
```

**Source of the new facts:** (f), (d).

### R9. `checks/aJ-tpl-1.tex`: Claim C2, same paragraph: after "Work was done"

**Old:**

```
with \texttt{completes} 0 and \texttt{above} 0 (output \texttt{run\_maxima.out} of the report).
```

**New:**

```
with \texttt{completes} 0 and \texttt{above} 0 (output \texttt{run\_maxima.out} of the report). Each log has 291 root lines, one for every root; in every root line the tasks counted equal the tasks searched (fields \texttt{pairRootCands} and \texttt{pairRoots}), and the fields \texttt{N4=} and \texttt{m=} are the value and the number of blocks of the list member with that number; the field \texttt{rootsTotal=} of the line \texttt{SUMMARY} is 291; 147 of the 291 roots have no task; and 0 of the 291 roots differ between the two runs in these fields (output \texttt{work\_fields.out} of version 2 of the report; a measurement by the author of the program). No acceptance script compares the header fields \texttt{orbits=} and \texttt{roots=} or the fields \texttt{N4=} and \texttt{m=} with the list.
```

**Source of the new facts:** (c), (d). Member `work_fields.out` of `solvers/integer-ranges-files-2.zip`, blocks "C2, run at 4760", "C2, second run at 4760" ("291 root lines for 291 roots", "first-level tasks 952151, searched 952151", "roots without a first-level task: 147", "every check passed: root lines, N4 and m against the list, tasks searched = tasks, SUMMARY, last line") and block "copies" ("291 roots in both, 0 differ"). Which script reads which field: `solvers/integer-ranges.md`, version 2, Section 12.3, first table. Field names `pairRootCands`, `pairRoots`, `rootsTotal` seen by me in `solvers/runs/d5_tau4760_f4750_g224.zip :: shard_0.log`.

### R10. `checks/aJ-tpl-1.tex`: Claim C2, same paragraph: "Not refused by the program"

**Old:**

```
\emph{Not refused by the program:} a list that cannot be read from some line on, and a list line of another form (places S1 and S2, excluded by the header fields above and by the form of the list, which has at most 10 blocks in a member);
```

**New:**

```
\emph{Not refused by the program:} a list that cannot be read from some line on, an empty list and a list that is cut at the end of a line, each of which the program takes as a shorter list and searches with exit status 0 and a complete log (places S1 and S7; for version 3 tested by its author with a binary built from the published source, output \texttt{deg4.out}; excluded for these runs by the header fields above); a shard index outside its range or an empty range of roots, which give a log without a root line (place S8; excluded by the 291 root lines of each log); a list line of another form (place S2, excluded by the form of the list, which has at most 10 blocks in a member);
```

**Source of the new facts:** (c), (d). `solvers/integer-ranges.md`, version 2, Section 12.2, paragraph "d5glue 7, 5, 3" (versions 5 and 3 built for the test from the published sources; "empty list: silent, exit 0, orbits=0 roots=0 and, in threshold mode, the last line RESULT: no complete partition"; "cut list: silent, orbits=199"; "shard=2/2 and roots=5-4: silent, no root line"), and Section 0, S7, S8.

### R11. `checks/aJ-tpl-1.tex`: Claim C3, paragraph "The stored logs and the integer ranges of the solvers agent's builder": head

**Old:**

```
(\path{solvers/integer-ranges.md}, version 1, Section 7, with the output \texttt{d4\_maxima.out} in \path{solvers/integer-ranges-files.zip}: an audit by the author of the programs, not a check by a second agent; the structure agent is to read it against the source).
```

**New:**

```
(\path{solvers/integer-ranges.md}, version 2, Sections 4, 7 and 12, with the output \texttt{d4\_maxima.out} in \path{solvers/integer-ranges-files.zip} and the outputs \texttt{d4\_work\_fields.out}, \texttt{deg3.out}, \texttt{deg5.out} and \texttt{deg6.out} in \path{solvers/integer-ranges-files-2.zip}, both in Table~\ref{tab:J:C5}: an audit by the author of the programs, not a check by a second agent; on 19 November the literature agent read this part of the report against the sources and tested it, see the end of this paragraph).
```

**Source of the new facts:** (f). Section 7 keeps its number; the facts on the builds added below are in Sections 4 (relations of the lists), 12.2 (tests) and 12.3 (work fields of the builds). Second reading: `literature/solvers-integer-ranges-level4-reading.md` (literature agent, 19 November 2026, 01:02 UTC; 9,521 bytes, sha256 780a0f41c4ed77ff43452cde9fb07e048add4586d980b4e8749e6cd45ab29216, recomputed; opened by me; its tests not repeated by me), head ("Scope: Sections 7 and 7.1, S9 to S11 and the list builds of Section 12; not the level-5 engine").

### R12. `checks/aJ-tpl-1.tex`: Claim C3, same paragraph: end (new places S9, S10, S11 for the list builder)

**Old:**

```
and the total of its histogram against the number of the partitions of 14 labels (read from the code by the author).
```

**New:**

```
and the total of its histogram against the number of the partitions of 14 labels (read from the code by the author). \emph{Degenerate inputs} (version 2 of the report, Section 12; tests by the author of the programs with the released binaries on its machine, 18 and 19 November; places S9 to S11 of Appendix~\ref{app:C}, Section~\ref{sec:C:evidence}; each was found by the author of the programs, not by a second agent). \emph{(S9)} \texttt{d4canon} and \texttt{d4orbits} print their line of success on an empty or missing leaf file (``total: 0 orbits, 0 labelled partitions (from 0 input leaves)'', exit status 0) and accept a leaf file that is cut at the end of a line. No script compares the number of leaves that \texttt{d4canon} read with the logs of the shards: \texttt{merge\_d4.sh} prints the line and does not compare it. The author made the comparison (output \texttt{d4\_work\_fields.out}): equal, with the numbers 1{,}097{,}725 and 177{,}938 given above, and with 93{,}656 leaves and 1{,}972 orbits for a third build, at the floor 4750 in 16 shards (\path{solvers/lists/d4_list_f4750.zip}), whose orbit file is the list file that the runs of Claim~\ref{C:H5} read. \emph{(S10)} On a leaf line whose string is too short the behaviour of \texttt{d4canon} is not defined: in 14 of the 16 runs of the test it wrote an orbit that does not exist and printed ``consistency ok'', and in 2 it ended with ``consistency FAILED''. This did not occur in a build: by \texttt{d4\_work\_fields.out} the leaf files of the builds have 0 malformed lines (three fields and a string of 30 block numbers in every line), and every leaf file has the number of lines that its log states. \emph{(S11)} \texttt{d4search} maps the table files of level 3 into memory without a test of their sizes. By the report of the author, a table that is cut by a memory page or more ends the program with a memory fault; a table that is cut by less is read with zeros at its end, without a message (tested: three tables cut to half their size, and one table without its last 2 bytes, which gave exit status 0). The shard logs carry no hash of the tables. On the machine of the author the tables have the expected sizes and are byte-identical to a rebuild (Section~\ref{sec:J:C1}); for the builds on the other machines the check that does not depend on the tables is the byte comparison of the lists with those of the other builder. \emph{A shard index outside its range} gives a summary line with 0 nodes, an empty leaf file and exit status 0. This did not occur: \texttt{check\_d4\_shards.py} requires every shard index exactly once, and the smallest number of nodes of a shard is 3{,}392{,}250{,}792 in the build at the floor 4720, 757{,}336{,}195 at 4740 and 696{,}060{,}586 at 4750. The numbers of tasks and of roots in the shard logs (floor 4720: 1{,}549{,}892 and 23{,}394; floor 4740: 284{,}114 and 4{,}604; floor 4750: 221{,}426 and 3{,}806) are those that the program computes again on the machine of the author (output \texttt{deg6.out}). \emph{The second reading} (\path{literature/solvers-integer-ranges-level4-reading.md}, of 19 November, with its scripts and outputs in \path{literature/solvers-integer-ranges-level4-reading-tests.zip}, both in Table~\ref{tab:J:C3}; a check by a second agent: the literature agent is the author of the other builder and wrote none of the programs of the solvers agent; it read version 2 of the report; its tests were not repeated for this appendix). The reader read the five sources of the builder and of its tables in full, built them, and agrees with the verdict of the author on the integer ranges. With a script of its own, ``written without reading \texttt{d4\_work\_fields.py}'', it counted the fields of the four builds in the published archives and found every number of \texttt{d4\_work\_fields.out} right: the shard logs, the tasks and the roots, the leaves of the logs, of the leaf files and of the orbit program, and the orbits. By its tests none of the 1{,}595{,}515 leaf lines of the four builds is malformed, and the four lists of the solvers agent are, byte for byte, the pair-free lines above the floor of its own lists. It ran two shards again with the published program: shard 0 of 64 of the build at 4740 (``the log equal but for the time, the leaf file byte-identical'') and shard 0 of 16 of the build at 4750 (``every line equal but the first''). It confirms the places S9 and S10 with tests of its own. \emph{Two findings go beyond the report of the author.} First, the build at the floor 4750 was not made by the published program: the first line of each of its 16 shard logs has no field \texttt{coupled=}, which by the reader the published source always prints. The first lines of the 16 logs were read for this appendix: none has the field. The orchestrator found the same in the archive, and found the field in every first line of the logs of the three other builds (status log, entry of 19 November, 01:05 UTC). In the words of the reader, ``the audit's reading of the source does not cover this build''. What stands for the build, by the reader: the one shard of 16 that it ran again, and the list, which is the pair-free part of the reader's own list of the floor 4750 and the first 1{,}972 lines of the build at 4740. Second, place S11 is wider than the report of the author says: with a cut file for one of several of the smaller tables the program ended with exit status 0 and its usual summary line and found fewer leaves or none (at the floor 4787, where 388 leaves are right, 364 leaves in one test and 0 in others), with the numbers of roots and of tasks unchanged. So the numbers of tasks and of roots in the shard logs cannot show a damaged table; the byte comparison of the lists with those of the other builder can. The reader lists what it did not check: 654 of the 656 shards were not run again, among them the shards 1 to 15 of the build at 4750; the scripts \texttt{merge\_d4.sh} and \texttt{derive\_lit\_list.py}; the rules of the builder as mathematics; and the tables on the machines of the builds, which cannot be seen.
```

**Source of the new facts:** (d). `solvers/integer-ranges.md`, version 2, Section 0 (S9, S10, S11), Section 12.2 (tables "d4search" and "d4canon, d4orbits", with the 16 runs: 3 in `deg3.out`, 10 in `deg5.out`, 3 in `deg3_first_execution_cutstring.txt`), Section 12.3 (table of the fields of the list builds: "no script (merge_d4.sh prints the line and does not compare it)"; table of the builds). Values: member `d4_work_fields.out` (blocks of the floors 4720, 4740, 4750: shard logs, tasks, roots, smallest number of nodes of a shard, leaves, orbits, "malformed lines 0", "every file has the number of lines of its log: yes"), member `deg6.out` (tasks and roots recomputed), member `deg5.out` (10 runs of d4canon with "12 orbits ... consistency ok"), member `deg3_first_execution_cutstring.txt` (two "consistency FAILED"), all opened by me. That the orbit file of the build at 4750 is the list file of the runs of C2: member `run_list_table2.out`, last line of "RELATIONS BETWEEN THE LIST FILES". Second reading: `literature/solvers-integer-ranges-level4-reading.md` (literature agent, 19 November 2026, 01:02 UTC; 9,521 bytes, sha256 780a0f41c4ed77ff43452cde9fb07e048add4586d980b4e8749e6cd45ab29216, recomputed; opened by me; its tests not repeated by me): head ("I wrote none of the programs audited there"), Result, Section 1 (five sources in full, 686 lines; built), Section 2 (S9, S10 confirmed; S11 "confirmed, and wider than stated", table with 364 and 0 leaves, "has the roots and tasks of the reference"), Section 3 (table of the four builds; "Every number of d4_work_fields.out is right"; lists byte for byte; two shards run again; "The build at 4750 was not made by the published program"; "So the audit's reading of the source does not cover this build"), Section 5 (not checked). Read by me: the first lines of the 16 files `shard_i.log` of `solvers/lists/d4_list_f4750.zip` are "floor 4750/1, 3806 roots, pairfree=1 kernel=1 rank2=1 direct>=20 lpb=21..23 jlo=4"; the string "coupled=" occurs in none of the 17 log files of the archive. Orchestrator: `STATUS-log-3.md`, entry "2026-11-19 (01:05 UTC, clock)", item (2): "in `solvers/lists/d4_list_f4750.zip` 0 of 16 first lines have "coupled=" ...; in the builds at 4720, 4740 and 4736 all 512, 64 and 64 first lines have "coupled=22,26,28"".

### R13. `checks/aJ-tpl-1.tex`: Claim C4, line "Sources of the figures"

**Old:**

```
\path{solvers/integer-ranges.md}, version 1, Sections 3 to 5 and 9.1;
```

**New:**

```
\path{solvers/integer-ranges.md}, version 2, Sections 3 to 5, 9.1 and 12, with the outputs \texttt{run\_list\_table2.out}, \texttt{work\_fields.out} and \texttt{deg4.out} in \path{solvers/integer-ranges-files-2.zip} (Table~\ref{tab:J:C5}); the entry of 19 November, 00:26 UTC, of \path{STATUS-log-continued.md};
```

**Source of the new facts:** (f).

### R14. `checks/aJ-tpl-1.tex`: Claim C4, paragraph "Second runs and checkers": the clause on the outstanding check of list run 2 (third of the three sentences of order (a))

**Old:**

```
the check by the solvers agent like run 1 was outstanding when this draft was closed. Threshold run: two runs on two machines.
```

**New:**

```
for version 2 of its report (19 November) the solvers agent measured them with the programs that it used for run 1 and compared the two runs root by root, with the result ``0 of 4,185 root lines differ in a deterministic field; the leaf files are the same set of lines (sha256 of the sorted lines 37472a74...f41664)'' (\path{solvers/integer-ranges.md}, version 2, Section 12.3; by the output \texttt{work\_fields.out} the fields compared are the value and the number of blocks of the root, the tasks counted, the tasks searched, the nodes, the complete partitions scored and the leaves). This comparison is by the author of the engine, with a program of its own, and not by a second agent; the entry of 19 November, 00:26 UTC, of the status log of the orchestrator, on whose machine run 2 was made, records the result. Threshold run: two runs on two machines.
```

**Source of the new facts:** (a). Quote: `solvers/integer-ranges.md`, version 2, Section 12.3, table "The values, run by run", row "C4, list run 1 and list run 2 (orchestrator's machine)", last column. Fields: member `work_fields.out`, block "copies" ("4185 roots in both, 0 differ in (N4, m, tasks, searched, nodes, complete partitions, leaves)"; "leaf files of the two runs as sets of lines: EQUAL"). Status log: `STATUS-log-continued.md`, entry "2026-11-19 (00:26 UTC, clock)", item (4): "Claim C4, second list run (the logs I published): 0 of 4,185 root lines differ from run 1 and the leaf files are equal as sets of lines." Who compared: the solvers agent (program `work_fields.py`). My own comparison of the two archives (not in the paper): 0 of 4,185 root lines differ in 17 fields; the sorted leaf lines have the sha256 37472a7421403bbee42004195eb47b7f07b6a48cce56e9d1d6fc35a748f41664.

### R15. `checks/aJ-tpl-1.tex`: Claim C4, paragraph "The stored logs and the integer ranges of d5glue, version 5, and of d5orbits": head and "The list was read"

**Old:**

```
(\path{solvers/integer-ranges.md}, version 1, Sections 3, 4, 5 and 9.1: an audit by the author of the programs, not a check by a second agent; the places S1 to S6 are those of Appendix~\ref{app:C}, Section~\ref{sec:C:evidence}). \emph{The list was read:} the header of each of the 16 logs of list run 1 and of each of the two threshold runs states \texttt{orbits=4185} and \texttt{roots=4185}; the list file has 4{,}185 lines, all with a value above the threshold of the run and none at or below the floor; all 48 meta files carry its sha256 (measured).
```

**New:**

```
(\path{solvers/integer-ranges.md}, version 2, Sections 3, 4, 5, 9.1 and 12: an audit by the author of the programs, not a check by a second agent; the places S1 to S11 are those of Appendix~\ref{app:C}, Section~\ref{sec:C:evidence}). \emph{The list was read:} the header of each of the 16 logs of list run 1, of list run 2 and of each of the two threshold runs states \texttt{orbits=4185} and \texttt{roots=4185}; the list file has 4{,}185 lines, all with a value above the threshold of the run and none at or below the floor; all 64 meta files carry its sha256 (measured by the author of the engine, output \texttt{run\_list\_table2.out}; no acceptance script compares the two header fields with the list).
```

**Source of the new facts:** (f), (a), (c). `solvers/integer-ranges.md`, version 2, Section 4, table of runs, rows "C4, list run", "C4, threshold run, first/second", "C4, list run 2 (orchestrator's machine)": "4185, 4185 in all 16", "16 of 16", "equal"; member `run_list_table2.out`, the four lines of these runs. 64 = 4 times 16. For list run 2 also read by me in the 16 logs and meta files of the archive.

### R16. `checks/aJ-tpl-1.tex`: Claim C4, same paragraph: "Work was done", list run

**Old:**

```
list run 1: \texttt{pairRoots} 25{,}080{,}742,
```

**New:**

```
list run 1 and list run 2 (for run 2 by the output \texttt{work\_fields.out}; the lines \texttt{SUMMARY} of its 16 logs were also added up for this appendix, with the same sums): \texttt{pairRoots} 25{,}080{,}742,
```

**Source of the new facts:** (a). Member `work_fields.out`, block "C4, list run 2 at 4740 (orchestrator's machine)": "first-level tasks 25080742, searched 25080742; nodes 198270377; complete partitions scored 647334; leaves above tau 119610". My own sums over the 16 lines SUMMARY of `solvers/runs/d5_tau4740_1_f4740_1_g589_2_list_run2_orchestrator.zip`: pairRoots 25,080,742, nodes 198,270,377, completes 647,334, above 119,610.

### R17. `checks/aJ-tpl-1.tex`: Claim C4, same paragraph: after the sums of the threshold runs

**Old:**

```
\texttt{completes} 547{,}940, \texttt{above} 0. \emph{Verdict} for version 5:
```

**New:**

```
\texttt{completes} 547{,}940, \texttt{above} 0. In each of the four runs there are 4{,}185 root lines, one for every root; in every root line the tasks counted equal the tasks searched (fields \texttt{pairRootCands} and \texttt{pairRoots}) and the fields \texttt{N4=} and \texttt{m=} are those of the list member with that number; 2{,}213 roots have no task; the 16 leaf files of each list run have the 119{,}610 lines of its logs; and the report of the orbit program on list run 1 states that it read 119{,}610 leaves (output \texttt{work\_fields.out}; for this claim the number of leaves that the orbit program read was compared with the logs by hand at the time and by this output now, not by a script of the acceptance). \emph{Verdict} for version 5:
```

**Source of the new facts:** (c), (d). Member `work_fields.out`, the four blocks of C4 ("4185 root lines for 4185 roots"; "roots without a first-level task: 2213"; "leaf files in the archives: 16 files, 119610 lines; leaves of the logs 119610: EQUAL"; "report of the orbit program: input 119610 leaves"). "by hand in the record, checked here": `solvers/integer-ranges.md`, version 2, Section 12.3, first table, row "leaves read by the orbit program".

### R18. `checks/aJ-tpl-1.tex`: Claim C4, same paragraph: last sentence "For list run 2 no record is stored"

**Old:**

```
For list run 2 no record is stored (paragraph ``Second runs and checkers'').
```

**New:**

```
\emph{Degenerate inputs} (version 2 of the report, Section 12.2; for version 5 tested by its author with a binary that it built from the published source and that has the sha256 of the binary named in the meta files of the runs; output \texttt{deg4.out}): version 5 takes an empty list and a list that is cut at the end of a line as a shorter list and writes a complete log with exit status 0 (places S1 and S7), and a shard index outside its range or an empty range of roots gives a log without a root line (place S8); \texttt{d5orbits} prints ``D5ORBITS OK'' with ``input: 0 leaves'' on an empty input (place S9). For the four runs these are excluded by the header fields, the root lines and the numbers of leaves above. Each of these places was found by the author of the programs. \emph{The record of list run 2} is the archive of Table~\ref{tab:J:C4}: 16 logs, 16 meta files and 16 leaf files. Its meta files state one host name, \texttt{threads=4}, \texttt{exit=0} and the sha256 of the source, of the binary and of the list that the meta files of run 1 state (read for this appendix).
```

**Source of the new facts:** (a), (d). Tests of version 5: `solvers/integer-ranges.md`, version 2, Section 12.2, paragraph "d5glue 7, 5, 3" and table "d5orbits_stream ... and d5orbits". List run 2: read by me in the 16 files `shard_i.meta` of the archive: host [identifier of the machine], threads=4, exit=0, source_sha256 2b1ff5e1..., binary_sha256 b471e029..., list_sha256 1e793e74...; the 16 meta files of `..._list_run1_runner3.zip` state the same three hashes.

### R19. `checks/aJ-tpl-1.tex`: Claim C4, table of files (%%TABLE C4): two M lines for the logs of list run 2

**Old:**

```
in the folder since 18 November, unchanged from 12 November
```

**New:**

```
in the folder since 18 November, unchanged from 12 November
M solvers/runs/d5_tau4740_1_f4740_1_g589_2_list_run2_orchestrator.zip :: shard_0.log | log of shard 0 of list run 2 (one of its 16 logs)
M solvers/runs/d5_tau4740_1_f4740_1_g589_2_list_run2_orchestrator.zip :: shard_0.meta | the meta file of that shard
```

**Source of the new facts:** (f). Members exist (`d5_tau4740_1_f4740_1_g589_2_list/shard_0.log`, `.../shard_0.meta`).

### R20. `checks/aJ-tpl-1.tex`: Claim C4, paragraph "Machines and time": list run 2

**Old:**

```
List run 2, on the orchestrator's machine: time not stated.
```

**New:**

```
List run 2, on the orchestrator's machine: \PE{} does not state the time; by the fields \texttt{started} and \texttt{finished} of its 16 meta files it ran on 12 November from 05:36:24 to 06:04:19, and the 16 differences add up to 1{,}675 s, 0.47 machine-hours (read and added up for this appendix).
```

**Source of the new facts:** (a). Read and added up by me from the 16 files `shard_i.meta` of the archive of list run 2 (started min 2026-11-12T05:36:24Z, finished max 2026-11-12T06:04:19Z, sum of finished minus started 1675 s; 1675/3600 = 0.4653, nearest 0.47). The same computation for run 1 gives 1823 s = 0.51, the figure already in the paper.

### R21. `checks/aJ-tpl-1.tex`: Claim C4, paragraph "Kept, not kept"

**Old:**

```
with its 16 leaf files; the check by the solvers agent like run 1 was outstanding when this draft was closed.
```

**New:**

```
with its 16 leaf files; the solvers agent compared it with run 1 for version 2 of its report, of 19 November (paragraph ``Second runs and checkers'').
```

**Source of the new facts:** (a). As above.

### R22. `checks/aJ-tpl-2.tex`: Claim C5, line "Sources of the figures"

**Old:**

```
\path{solvers/integer-ranges.md}, version 1 (an audit by the author of the programs), with the outputs \texttt{run\_list\_table.out}, \texttt{run\_maxima.out}, \texttt{orbit\_maxima.out} and \texttt{bits\_runs.out} in \path{solvers/integer-ranges-files.zip};
```

**New:**

```
\path{solvers/integer-ranges.md}, version 2 (an audit by the author of the programs), with the outputs \texttt{run\_list\_table.out}, \texttt{run\_maxima.out}, \texttt{orbit\_maxima.out} and \texttt{bits\_runs.out} in \path{solvers/integer-ranges-files.zip} and the outputs \texttt{run\_list\_table2.out}, \texttt{work\_fields.out}, \texttt{deg1.out}, \texttt{deg2.out} and \texttt{deg3.out} in \path{solvers/integer-ranges-files-2.zip}; the entry of 19 November, 00:26 UTC, of \path{STATUS-log-continued.md};
```

**Source of the new facts:** (f).

### R23. `checks/aJ-tpl-2.tex`: Claim C5, paragraph "The programs beside the engine": the bracket on check_d5_runs_lowmem.py

**Old:**

```
with the number of lines of the list: \path{solvers/integer-ranges.md}, Section 2.5, place S1, where this is proposed for the list of errata)
```

**New:**

```
with the number of lines of the list, and no other script of the acceptance does: \path{solvers/integer-ranges.md}, version 2, Sections 2.5 and 12.3, places S1 and S7; its Section 12.4 proposes the comparison for the list of errata)
```

**Source of the new facts:** (c), (f). `solvers/integer-ranges.md`, version 2, Section 2.5 (S1; unchanged text of version 1), Section 12.3, first table (rows header `orbits=`: "no"; header `roots=`: "none compares it with the list"), Section 12.4, item 1.

### R24. `checks/aJ-tpl-2.tex`: Claim C5, table of files (%%TABLE C5): the F line of the audit archive; M lines for its outputs; F and M lines for the second archive

**Old:**

```
F solvers/integer-ranges-files.zip | programs and outputs behind the report \texttt{solvers/integer-ranges.md}, version 1
```

**New:**

```
F solvers/integer-ranges-files.zip | programs and outputs behind the report \texttt{solvers/integer-ranges.md}: the archive of its version 1, unchanged in version 2
M solvers/integer-ranges-files.zip :: run_list_table.out | ten runs of the engine against their lists (18 November)
M solvers/integer-ranges-files.zip :: run_maxima.out | the largest values of every log of every run
M solvers/integer-ranges-files.zip :: orbit_maxima.out | the largest values of the records of runs K and J
M solvers/integer-ranges-files.zip :: bits_runs.out | the sizes of the 128-bit expressions
M solvers/integer-ranges-files.zip :: d4_maxima.out | the list builds at the floors 4720 and 4740
F solvers/integer-ranges-files-2.zip | programs and outputs that version 2 of the report adds (19 November)
M solvers/integer-ranges-files-2.zip :: README.txt | what each program and output is
M solvers/integer-ranges-files-2.zip :: run_list_table2.out | sixteen runs of the engine against six lists: the header fields \texttt{orbits=} and \texttt{roots=}, the meta files
M solvers/integer-ranges-files-2.zip :: work_fields.out | the fields of every log of the sixteen runs against the lists; the copies root by root
M solvers/integer-ranges-files-2.zip :: d4_work_fields.out | the fields of the logs of the four list builds of level 4
M solvers/integer-ranges-files-2.zip :: deg1.out | degenerate options and inputs: \texttt{d5glue}, version 7.3
M solvers/integer-ranges-files-2.zip :: deg2.out | the run scripts and the acceptance chain of run K on degenerate inputs
M solvers/integer-ranges-files-2.zip :: deg3.out | the orbit programs, \texttt{d4search}, \texttt{d4canon}, \texttt{d4orbits} and the Python scripts
M solvers/integer-ranges-files-2.zip :: deg4.out | \texttt{d5glue}, versions 7, 5 and 3
M solvers/integer-ranges-files-2.zip :: deg5.out | \texttt{d4canon} and \texttt{d4orbits} on a cut string; \texttt{d4search} with damaged tables
M solvers/integer-ranges-files-2.zip :: deg6.out | tasks and roots of the four list builds, computed again
```

**Source of the new facts:** (f). `solvers/integer-ranges-files-2.zip`: 46,324 bytes, sha256 f27371b8...b685, recomputed; 22 members; every member named exists. `solvers/integer-ranges.md`, version 2, Section 11 (what each file is; "the first zip is unchanged").

### R25. `checks/aJ-tpl-2.tex`: Claim C5, paragraph "What the stored logs show": head

**Old:**

```
(measured by the solvers agent from the 153 published job archives with two programs that read nothing else; \path{solvers/integer-ranges.md}, Sections 2.4, 3, 4 and 9.1).
```

**New:**

```
(measured by the solvers agent, the author of the programs, from the 153 published job archives with programs that read nothing else; \path{solvers/integer-ranges.md}, version 2, Sections 2.4, 3, 4, 9.1 and 12.3).
```

**Source of the new facts:** (f). Version 2 adds the program `work_fields.py` (Section 12.3) to `run_list_table.py` and `run_maxima.py`.

### R26. `checks/aJ-tpl-2.tex`: Claim C5, same paragraph: after "The list was read"

**Old:**

```
each of the 153 meta files carries the sha256 of the list. \emph{Work was done:}
```

**New:**

```
each of the 153 meta files carries the sha256 of the list. No acceptance script compares the field \texttt{orbits=} or the field \texttt{roots=} with the list (place S7 in the next paragraph). The comparison stated here was made by the author of the programs (output \texttt{run\_list\_table.out} of version 1 of its report, of 18 November, and output \texttt{run\_list\_table2.out} of version 2, of 19 November). For the list of run K the orchestrator counted the lines on its own machine: 30{,}179 lines, in a file with the sha256 of the list that its acceptance output of 12 November names (status log, entry of 19 November, 00:26 UTC). \emph{Work was done:}
```

**Source of the new facts:** (c). No script: `solvers/integer-ranges.md`, version 2, Sections 12.1 (item 1) and 12.3. Orchestrator: `STATUS-log-continued.md`, entry of 2026-11-19, 00:26 UTC, item (4): "My own count of the list of run K on my machine is 30,179 lines (sha256 89ad833b...6207, the hash in my acceptance output of 12 November, which also has "all 30090 roots covered")."

### R27. `checks/aJ-tpl-2.tex`: Claim C5, same paragraph: after the sentence on the 35,730 root lines

**Old:**

```
The 76 logs of a copy have 35{,}730 root lines, because a piece has a root line for every root of its shard.
```

**New:**

```
The 76 logs of a copy have 35{,}730 root lines, because a piece has a root line for every root of its shard. By the output \texttt{work\_fields.out} of version 2 of the report these are root lines for all 30{,}090 roots, each root once in its shard or once in every piece of its shard; in every root line the fields \texttt{N4=} and \texttt{m=} are the value and the number of blocks of the list member with that number; the tasks counted equal the tasks searched (fields \texttt{pairRootCands} and \texttt{pairRoots}; in the logs of pieces the fields \texttt{tasksdone=} of a root add up to its field \texttt{tasks=}); the field \texttt{rootsTotal=} of every line \texttt{SUMMARY} is 30090; the last line of every log is the line \texttt{CLOSELIST}; 24{,}055 roots have no task and no node; the 76 reports of the orbit program and the manifests of each copy state 352{,}761{,}625 leaves, the number of the logs; and 0 of the 30{,}090 roots differ between the two copies, and 0 of the 470 roots of the control job from copy 1, in value, blocks, tasks counted, tasks searched, nodes, complete partitions and leaves. Of these fields the acceptance scripts read the root lines (for the coverage), the sums, the last line and the numbers of leaves; they do not read \texttt{N4=}, \texttt{m=} and \texttt{rootsTotal=}, and for a shard that is not cut into pieces they read \texttt{pairRoots} for the sums only (Section 12.3 of the report).
```

**Source of the new facts:** (c), (d). Member `work_fields.out`, blocks "run K, copy 1", "run K, copy 2", "run K, control job (shard 55)" and "copies"; `solvers/integer-ranges.md`, version 2, Section 12.3, first table (who reads which field) and second table (row K: 24,055 roots without task; "0 of 30,090 roots differ between the copies"; control job "0 of the 470 root lines differ").

### R28. `checks/aJ-tpl-2.tex`: Claim C5, paragraph "Integer ranges, floating point, and inputs that are not refused": head

**Old:**

```
(\path{solvers/integer-ranges.md}, version 1, Sections 0, 2, 3, 5, 6 and 8: an audit by the author of the programs on its own machine, not a check by a second agent; the structure agent is to read it against the source. Appendix~\ref{app:C}, Section~\ref{sec:C:evidence}, gives the method and the six places S1 to S6 where a wrong input is not refused; here are the numbers for run K).
```

**New:**

```
(\path{solvers/integer-ranges.md}, version 2, Sections 0, 2, 3, 5, 6, 8 and 12: an audit by the author of the programs on its own machine, not a check by a second agent; the structure agent is to read it against the source. Appendix~\ref{app:C}, Section~\ref{sec:C:evidence}, gives the method and the eleven places S1 to S11: six where a wrong input is not refused and five, found with degenerate inputs, where a program ends with a line of success; here are the numbers for run K).
```

**Source of the new facts:** (f), (d). Sections 0, 2, 3, 5, 6, 8 keep their numbers and, apart from the additions listed in the head of version 2, their text; Section 12 is new.

### R29. `checks/aJ-tpl-2.tex`: Claim C5, same paragraph: the last sentence "Awaited: ..." replaced by the places S7 to S9 for run K

**Old:**

```
\emph{Awaited:} a section on degenerate options and inputs (a thread count of 0, empty or cut-off inputs), announced for version 2 of the report.
```

**New:**

```
\emph{Degenerate options and inputs} (version 2 of the report, Section 12; tests by the author of the programs with the released binaries on its machine, 18 and 19 November; outputs \texttt{deg1.out}, \texttt{deg2.out} and \texttt{deg3.out}, Table~\ref{tab:J:C5}; each place was found by the author of the programs, not by a second agent). \emph{(S7) An empty or cut list.} The engine treats an empty file, a directory or \texttt{/dev/null} given as the list as a list without members, and a list that is cut at the end of a line as a shorter list: exit status 0 and a complete log, with \texttt{orbits=0 roots=0} in the header and the last line ``CLOSELIST: 0 leaves'' in the first case, and with \texttt{orbits=200} for a list of 291 lines cut after line 200. The acceptance chain accepts such logs when the meta file carries the hash of the right list: in a test through the scripts of run K, on a run of two shards, \texttt{close\_accept\_parts.py} printed ``CLOSURE ACCEPTED'' on logs with \texttt{orbits=0 roots=0} and on logs with \texttt{orbits=200} (cases H4 and H5 of \texttt{deg2.out}). With the hash of the file that was read in the meta file the same logs are refused; \texttt{run\_d5.sh} computes that hash in a reading of its own, so that the case needs a file that changes or is read wrongly between the two readings. No acceptance script compares \texttt{orbits=} or \texttt{roots=} with the list. \emph{It did not occur:} the header fields of the paragraph ``What the stored logs show'', which the author of the programs compared with the lists, in version 2 of its report (19 November) for the sixteen engine runs of its table, with the result ``equal'' for each, and the count of the orchestrator named there. \emph{(S8) Selections that select nothing.} A shard index outside its range, an empty range of roots, or a piece beyond the tasks give exit status 0 and a log without work (no root line and \texttt{rootsDone=0}, or root lines with \texttt{tasksdone=0}); an option that the engine does not know is ignored, so that a misspelt \texttt{listmode} gives a threshold run with \texttt{listmode=0} in the header; the option \texttt{roots=} is not printed in the header. The checkers refuse each of these through the coverage of the roots (case H2: ``CLOSURE ACCEPTANCE FAILED: coverage''). \emph{It did not occur:} every root has its root lines, and the header of every log states \texttt{listmode=1} (output \texttt{work\_fields.out}). \emph{(S9) Success on no input.} The orbit program and five scripts print their line of success on an empty input (\texttt{d5orbits\_stream}: ``D5ORBITS OK'' with ``input: 0 leaves''; the scripts \texttt{merge\_d5\_orbits.py}, \texttt{exceptions\_exact.py}, \texttt{check\_top\_nodes.py}, \texttt{compare\_d5\_orbits.py} and \texttt{derive\_lit\_list.py}) and accept an input that is cut at the end of a line. Their callers compare the number of leaves read with the logs (\texttt{reduce\_leaves.sh}, \texttt{close\_accept\_parts.py}, \texttt{compare\_copies.py}). \emph{It did not occur:} the 352{,}761{,}625 leaves of the reports, of the manifests and of the logs. \emph{Other outcomes of the tests:} a thread count of 0, a negative one or one that is not a number is refused by the OpenMP runtime with a warning and the default is used, and with 1, 300 and 2{,}000 threads the root lines of the test are the same in every field that does not depend on the thread schedule; a list that does not exist ends the engine with a stop, and an output directory that does not exist with a memory fault, in both cases without a log; logs that are cut, empty or missing, missing meta files and a shard that occurs twice were refused by the acceptance in each of eleven cases. The places S10 and S11 concern the list builder (Section~\ref{sec:J:C3}).
```

**Source of the new facts:** (c), (d). `solvers/integer-ranges.md`, version 2, Section 0 (S7, S8, S9), Section 12.1 (items 1 to 6), Section 12.2: table "d5glue 7.3" (rows list: empty file, a directory, /dev/null: "silent: exit 0; complete log with orbits=0 roots=0, SUMMARY rootsTotal=0 rootsDone=0, last line CLOSELIST: 0 leaves"; "cut after line 200: silent: orbits=200"; rows threads, shard, roots, piece, output, option), table "The run scripts and the acceptance chain" (H2, H4, H5, H6: "refused, each of the eleven"), table "d5orbits_stream ... and d5orbits", table "Python scripts"; Section 12.3 (callers). Members `deg2.out` (blocks H2, H4, H5, H6) and `deg1.out` (lines with `orbits=0 roots=0`, `orbits=200`, `rootsDone=0`, `listmode=0`), opened by me. "equal": `solvers/integer-ranges.md`, version 2, Section 4, table of runs, column "result", and `run_list_table2.out`.

### R30. `checks/aJ-tpl-2.tex`: Claim C7, line "Sources of the figures"

**Old:**

```
\path{solvers/integer-ranges.md}, version 1, Sections 3, 4, 5 and 9.1; \path{solvers/RUNBOOK-v7-J.md};
```

**New:**

```
\path{solvers/integer-ranges.md}, version 2, Sections 3, 4, 5, 9.1 and 12, with the outputs \texttt{run\_list\_table2.out}, \texttt{work\_fields.out} and \texttt{deg4.out} (Table~\ref{tab:J:C5}); \path{solvers/RUNBOOK-v7-J.md};
```

**Source of the new facts:** (f).

### R31. `checks/aJ-tpl-2.tex`: Claim C7, paragraph "What the stored logs show, and the integer ranges": head

**Old:**

```
(\path{solvers/integer-ranges.md}, version 1, Sections 3, 4, 5 and 9.1: an audit by the author of the programs, not a check by a second agent; method and limits
```

**New:**

```
(\path{solvers/integer-ranges.md}, version 2, Sections 3, 4, 5, 9.1 and 12: an audit by the author of the programs, not a check by a second agent; method and limits
```

**Source of the new facts:** (f).

### R32. `checks/aJ-tpl-2.tex`: Claim C7, same paragraph: "The list was read"

**Old:**

```
each of the 128 meta files carries the sha256 of the list (measured).
```

**New:**

```
each of the 128 meta files carries the sha256 of the list (measured by the author of the programs; no acceptance script compares the two header fields with the list: Section~\ref{sec:J:C5}, place S7).
```

**Source of the new facts:** (c). `solvers/integer-ranges.md`, version 2, Section 4 (rows J, copy 1 and copy 2: "30089, 29752 in all 64", "64 of 64", "equal") and Section 12.3.

### R33. `checks/aJ-tpl-2.tex`: Claim C7, same paragraph: "Work was done"

**Old:**

```
and the nodes outside direct mode are counted at depth 1 only; the lines \texttt{CLOSED}
```

**New:**

```
and the nodes outside direct mode are counted at depth 1 only; each copy has 29{,}752 root lines, one for every root, with the fields \texttt{N4=} and \texttt{m=} of the list member and with the tasks counted equal to the tasks searched; 23{,}963 roots have no task; the 64 reports of the orbit program and the manifests of each copy state 50{,}951{,}542 leaves; and 0 of the 29{,}752 roots differ between the two copies in these fields (output \texttt{work\_fields.out} of version 2 of the report); the lines \texttt{CLOSED}
```

**Source of the new facts:** (c), (d). Member `work_fields.out`, blocks "run J, copy 1", "run J, copy 2", "copies"; `solvers/integer-ranges.md`, version 2, Section 12.3, second table, row J.

### R34. `checks/aJ-tpl-2.tex`: Claim C7, same paragraph: "Not refused by the programs"

**Old:**

```
\emph{Not refused by the programs:} the places S1, S2, S3, S5 and S6, excluded for run J by the header fields above,
```

**New:**

```
\emph{Not refused by the programs:} the places S1, S2, S3, S5 and S6 and, with degenerate inputs, the places S7, S8 and S9 of Section~\ref{sec:J:C5} (for version 7 the tests of S7 and S8 were repeated by the author with the binary of the control job of run K; output \texttt{deg4.out}), excluded for run J by the header fields, the root lines and the numbers of leaves above,
```

**Source of the new facts:** (d). `solvers/integer-ranges.md`, version 2, Section 12.2, paragraph "d5glue 7, 5, 3": "Version 7: the binary of the control job (cadf846e...)"; "Every outcome is that of 7.3".

### R35. `checks/aJ-tpl-3.tex`: Claim C9, paragraph "The Computations of this claim", item of Computation comp:C:phi

**Old:**

```
Separately written: \texttt{mosc.cpp} of the structure agent with the log \texttt{logs\_mosc.txt}, and \texttt{mosc.cpp} of Verifier 2 with the log \texttt{mosc.log}.
```

**New:**

```
Separately written: \texttt{mosc.cpp} of the structure agent with the log \texttt{logs\_mosc.txt}, and \texttt{mosc.cpp} of Verifier 2 with the log \texttt{mosc.log}. The producer is the one program of the solvers agent behind this claim. Version 1 of the audit of that agent of its own programs said that the claim uses no program of it; version 2 corrects this (\path{solvers/integer-ranges.md}, version 2, Sections 1 and 7.1 and Section 10, correction 5; an audit by the author of the program, not a check by a second agent). By that audit the program reads no data and computes with counts of at most 15 in lanes of 8 bits (read from the code by its author). Its author ran it again for version 2 of that audit, of 19 November (a rerun; output \texttt{osctab.out}, with \texttt{exit=0}, in \path{solvers/integer-ranges-files-2.zip}): the row of the minima is the row of the Computation, the number of pairs with a strict decrease is 16935, and the constant \texttt{PHI} in the sources of the versions 3, 5, 7 and 7.3 of the search program is 0, 1, 2, 2, 2, 3 and then 4. What second agents checked of the table: each of the two agents named above computed the table again with a program of its own. The log of the structure agent has the same minima and the same 16935, and the log of Verifier 2 has the same row of minima and the same sixteen values of $\varphi$ (both logs read for this appendix). No report of another agent names the file \texttt{osctab.cpp}; so no report says that a second agent read this program.
```

**Source of the new facts:** (b). `solvers/integer-ranges.md`, version 2, head ("version 1 ... said that C9 uses no program of mine"), Section 1 (scope), Section 7 (`osctab.cpp`: counts of at most 15), Section 7.1, paragraph "The table phi (C9)", Section 10, correction 5, Section 13, row C9. Member `osctab.out` of `solvers/integer-ranges-files-2.zip` (opened): "osctab exit=0", the row of minima, "pairs (S, S+a) with mosc(S+a) < mosc(S): 16935", the four lines `static const u8 PHI[16] = {0, 1, 2, 2, 2, 3, 4, ...}`. Logs read by me: `structure/code-and-data.zip :: logs_mosc.txt` (table e=4: minima 0,1,2,2,2,3,4,4,4,4,4,4,4,5,5,4; "pairs ... : 16935"), `verification2/split-bound-check-code.zip :: mosc.log` ("smallest: 0 1 2 2 2 3 4 4 4 4 4 4 4 5 5 4", "phi: 0 1 2 2 2 3 4 4 4 4 4 4 4 4 4 4"). "No report of another agent names the file": my search for the string `osctab` in all `.md` files of `structure/`, `verification2/`, `literature/`, `designs/`, `reductions/` of the folder: no line.

### R36. `checks/aJ-tpl-3.tex`: Claim C9, table C9b, rows of Computation comp:C:phi: one M line

**Old:**

```
M solvers/solvers-code-v7.zip :: src/osctab.cpp | solvers agent: the producer
```

**New:**

```
M solvers/solvers-code-v7.zip :: src/osctab.cpp | solvers agent: the producer
M solvers/integer-ranges-files-2.zip :: osctab.out | solvers agent: output of its rerun for version 2 of its audit, with the constant of the four versions of the search program
```

**Source of the new facts:** (b), (f).

### R37. `aC-search.tex`: Computation comp:C:phi, provenance paragraph

**Old:**

```
The three tables agree. The set function $\mosc$ is not monotone
```

**New:**

```
The three tables agree. The producer is a program of the solvers agent, and by Table~\ref{tab:comp} this Computation belongs to Claim~\ref{C:lists}. Its author ran it again for version 2 of its report, of 19 November 2026 (a rerun; output \file{osctab.out} in \file{solvers/integer-ranges-files-2.zip}), with the same row of minima and the same number of pairs given below; by the same output the constant \texttt{PHI} in the sources of the versions 3, 5, 7 and 7.3 of the search program is the function $\varphi$ above (\file{solvers/integer-ranges.md}, version 2, Section 7.1; an audit by the author of the program, which in its version 1 had said that Claim~\ref{C:lists} uses no program of its author). The set function $\mosc$ is not monotone
```

**Source of the new facts:** (b). `solvers/integer-ranges.md`, version 2, Section 7.1, paragraph "The table phi (C9)", and Section 10, correction 5; member `osctab.out` of `solvers/integer-ranges-files-2.zip` (opened).

### R38. `aC-search.tex`: Table tab:C:evidence, row "Reduction and acceptance of runs J and K", last cell

**Old:**

```
does not compare it with the list file (place S1 below).
```

**New:**

```
does not compare it with the list file (places S1 and S7 below).
```

**Source of the new facts:** (c).

### R39. `aC-search.tex`: Table tab:C:evidence, row "Integer ranges, floating point, reading of the inputs (all steps)", third cell: version

**Old:**

```
Audit by the author of the program (\file{solvers/integer-ranges.md}, version 1): the values
```

**New:**

```
Audit by the author of the program (\file{solvers/integer-ranges.md}, version 2): the values
```

**Source of the new facts:** (f).

### R40. `aC-search.tex`: Same row: end of the third cell and the fourth cell

**Old:**

```
the header of every log against the lines of its list (Table~\ref{tab:C:lists}). & An audit by the author, on its own machine. Six places where a wrong input is not refused (S1 to S6 below). To be read against the source by the structure agent. Degenerate options and inputs: announced for version 2 of the report.
```

**New:**

```
the header and the root lines of every log against its list (Table~\ref{tab:C:lists}); tests of every program and of the acceptance scripts with degenerate options and inputs. & An audit by the author, on its own machine. Six places where a wrong input is not refused and five where a degenerate input gives a line of success (S1 to S11 below). Among them: the acceptance accepts the log of a run on an empty or cut list, and no acceptance script compares the number of list members read or the number of roots with the list. To be read against the source by the structure agent.
```

**Source of the new facts:** (c), (d). `solvers/integer-ranges.md`, version 2, Sections 0, 4, 12.

### R41. `aC-search.tex`: Paragraph "The verdicts and their scope", second paragraph (comparison of the versions)

**Old:**

```
(\file{solvers/integer-ranges.md}, version 1, Section 3) the author compared
```

**New:**

```
(\file{solvers/integer-ranges.md}, version 2, Section 3) the author compared
```

**Source of the new facts:** (f). Section 3 of version 2 has the three paragraphs "Version 7 against 7.3", "Version 5 against 7.3", "Version 3 against 7.3" that the sentence uses.

### R42. `aC-search.tex`: Paragraph "Integer ranges, floating point, and inputs that are not refused": first sentence

**Old:**

```
On 18 November 2026 the author of the program examined all its programs behind Claims~\ref{C:H4} to~\ref{C:runK} and~\ref{C:runJ}, at the order of the orchestrator, for integers that can leave their type, for floating point in a decision, and for inputs that are not refused (\file{solvers/integer-ranges.md}, version 1; the programs and outputs behind its numbers are in \file{solvers/integer-ranges-files.zip}).
```

**New:**

```
On 18 and 19 November 2026 the author of the program examined all its programs behind Claims~\ref{C:H4} to~\ref{C:runK} and~\ref{C:runJ} and its program for the table $\varphi$ (Computation~\ref{comp:C:phi}, which belongs to Claim~\ref{C:lists}), at the order of the orchestrator, for integers that can leave their type, for floating point in a decision, for inputs that are not refused and, in the second version of its report, for what the programs do with degenerate options and inputs (\file{solvers/integer-ranges.md}, version 2 of 19 November 2026; the programs and outputs behind its numbers are in \file{solvers/integer-ranges-files.zip}, \file{solvers/integer-ranges-files-2.zip} and \file{solvers/c1-d4search-rerun.zip}).
```

**Source of the new facts:** (b), (f). `solvers/integer-ranges.md`, version 2, head (dates, what version 2 adds, the three archives) and Section 1 (scope: "C9 (one Computation of it: the table phi of the search, produced by osctab.cpp)"). The quotation that follows in the unchanged text ("No place was found ...") is the first paragraph of Section 0 of version 2, word for word.

### R43. `aC-search.tex`: Table tab:C:lists: the row of the list run at 4740 (list run 2 is now among the stored logs)

**Old:**

```
list run at 4740 (5) & 16 & 4{,}185; 4{,}185 & \texttt{orbits=4185} \texttt{roots=4185} in all 16 & 16 of 16\\
```

**New:**

```
list run at 4740, two runs (5) & 16 and 16 & 4{,}185; 4{,}185 & \texttt{orbits=4185} \texttt{roots=4185} in all 32 & 32 of 32\\
```

**Source of the new facts:** (a). `solvers/integer-ranges.md`, version 2, Section 4, rows "C4, list run" and "C4, list run 2 (orchestrator's machine)"; member `run_list_table2.out`.

### R44. `aC-search.tex`: Text after Table tab:C:lists: the sentence on the runs that are not among the stored logs

**Old:**

```
The second list run at 4740 and the third run at 4760 are not among the stored logs (Section~\ref{sec:C:runs}).
```

**New:**

```
The third run at 4760 is not among the stored logs (Section~\ref{sec:C:runs}). The logs of the second list run at 4740 are in the folder since 18 November 2026 and are in the table since version 2 of the report. No script of the acceptance makes the comparison of the table (place S7 below). The author of the program made it for version 1 of its report (18 November 2026) and again for version 2 (19 November 2026), then for the sixteen runs of the engine that version 2 lists: the eleven runs of the table and five supporting list runs that were made with the version of the list run. The last line of its output \file{run_list_table2.out} is ``ALL RUNS: orbits= and roots= of every log equal to the list; all relations hold''. For the list of run K the orchestrator counted the lines on its own machine: 30{,}179, the value of the headers (status log, entry of 19 November 2026, 00:26 UTC). In version 2 the author also compared, for every root line of every run, the fields \texttt{N4=} and \texttt{m=} with the value and the number of blocks of the list member, and the number of the tasks that the program counted with the number that it searched; the last line of the output \file{work_fields.out} is ``ALL RUNS: every field has its expected value''.
```

**Source of the new facts:** (a), (c). `solvers/integer-ranges.md`, version 2, Section 4 (sixteen runs; "The last six rows are new in version 2"), Section 12.3. Last lines: members `run_list_table2.out` and `work_fields.out` (opened). Orchestrator: status log, entry of 00:26 UTC, item (4). Eleven runs of the table: K copy 1, K copy 2, control job, J copy 1, J copy 2, two list runs, two threshold runs at M, two runs at 4760.

### R45. `aC-search.tex`: Paragraph "What can be checked without the source, and what cannot": the rerun by a helper of the writer

**Old:**

```
their outputs are byte-identical to those in \file{solvers/integer-ranges-files.zip}. This repeats
```

**New:**

```
their outputs are byte-identical to those in \file{solvers/integer-ranges-files.zip}. On 19 November 2026 a helper of the writer ran, in the same way, the three programs of version 2 that read only the shared folder (\file{run_list_table2.py}, \file{work_fields.py} and \file{d4_work_fields.py}); their outputs are byte-identical to those in \file{solvers/integer-ranges-files-2.zip}. This repeats
```

**Source of the new facts:** New fact, rerun by me (a sub-agent of the author of the paper) on 19 November 2026, 00:35 UTC: `python3 <program> <root of the shared folder>` for the three programs; exit status 0 each; `cmp` with the members `run_list_table2.out`, `work_fields.out`, `d4_work_fields.out`: identical. Outputs and log kept in `/home/factory-user/work/hats/audit/Q2-rerun/` (`rerun.log`). That these three programs need only the shared folder: `solvers/integer-ranges.md`, version 2, Section 11, and `README.txt` of the archive.

### R46. `aC-search.tex`: Paragraph "Not in version 1" replaced by the paragraph "Degenerate options and inputs" with the places S7 to S11

**Old:**

```
\emph{Not in version 1.} A section on degenerate options and inputs (a thread count of 0, empty or cut-off inputs, selections that select nothing), ordered by the orchestrator, is announced for version 2 of the report. It was not in the folder when this was written.
```

**New:**

```
\emph{Degenerate options and inputs.} Version 2 of the report (19 November 2026, Section 12) adds what the orchestrator had ordered: for every program behind a claim, what it does with a thread count of 0, with an input that is missing, empty or cut off, and with a selection that selects nothing; and for every run, which stored field shows that the work was done and which acceptance script reads it. All tests are tests of the author of the programs, with the released binaries, on its own machine. For the programs of the list builder (S9 to S11) the literature agent made tests of its own on 19 November 2026 (a check by a second agent; see S11). For the search program, its orbit programs and the acceptance (S7, S8 and the part of S9 on Steps 9 and 10) no second agent has repeated a test. Its result: ``No run behind a claim is affected''. It names five more silent places, S7 to S11: a program ends with exit status 0 and a line that reads as success although its input was empty, cut off, or selected nothing. Each was found by the author of the programs.
\begin{itemize}[nosep]
\item[S7] \emph{An empty or cut list.} The search program, in all versions, treats an empty file, a directory or \texttt{/dev/null} given as the list as a list without members, and a list that is cut at the end of a line as a shorter list. It ends with exit status 0 and writes a complete log (tested with the versions 7.3, 7, 5 and 3). The header then states \texttt{orbits=0 roots=0}, or the number of the lines that were read. This is place S1 seen from the side of the acceptance. The test went through the scripts of run K (output \file{deg2.out}): the script of the acceptance printed \texttt{CLOSURE ACCEPTED} on the logs of a run on an empty file and of a run on a list of 291 lines cut after line 200, once the companion files carried the sha256 of the right list; with the sha256 of the file that was read, the logs are refused. The wrapper script computes that sha256 in a reading of its own, so that the case needs a file that changes or is read wrongly between the two readings; the author states that it knows no way in which this happened. As said under S1, no acceptance script compares the field \texttt{orbits=} or the field \texttt{roots=} with the list. It did not occur in a run of this paper: Table~\ref{tab:C:lists} and the paragraph after it.
\item[S8] \emph{Selections that select nothing.} A shard index outside its range, an empty range of roots, or a piece beyond the tasks give exit status 0 and a log without work. An option that the program does not know is ignored, so that a misspelt \texttt{listmode} gives a threshold run. The option \texttt{roots=} is not printed in the header. Check (A1) refuses each of these, because a root is then without its root line (tested through the scripts of run K). It did not occur: in every run every root has its root lines, the field \texttt{rootsTotal=} of every summary line is the number of the roots, and the header of every log of a list run states \texttt{listmode=1} (measured by the author; output \file{work_fields.out}).
\item[S9] \emph{Programs that report success on no input.} The two orbit programs of Step 9, the two orbit programs of the list builder of Appendix~\ref{app:B} and five scripts print their line of success on an empty input and accept an input that is cut at the end of a line. The callers of Steps 9 and 10 compare the number of the leaves that the orbit program read with the logs. One such comparison was missing: no script compared the number of the leaves that the orbit program of the list builder read with the logs of the list builds. The author made it for the four builds of its report: equal (output \file{d4_work_fields.out}). The literature agent counted the same with a script of its own: equal. For the runs of this appendix the numbers of leaves in the logs, in the manifests of the jobs and in the reports of the orbit program are equal (measured by the author; for the list run at 4740 the comparison had been made by hand).
\item[S10] \emph{A short leaf line in the list builder.} On a leaf line whose string is too short the first orbit program of the list builder reads outside an array; in 14 of the 16 runs of the test it wrote an orbit that does not exist and printed ``consistency ok''. It did not occur: every leaf line of the four builds has three fields and a string of 30 block numbers (0 malformed lines among 1{,}595{,}515; measured by the author, and again by the literature agent with a stricter test of its own).
\item[S11] \emph{The tables of level 3 in the list builder.} The search program of the list builder maps its table files into memory without a test of their sizes. By the report of the author, a table that is cut by a memory page or more ends the program with a memory fault; a table that is cut by less is read with zeros at its end, without a message (tested). The logs of the list builds carry no sha256 of the tables. On the machine of the author the tables have the expected sizes and are byte-identical to a rebuild of 18 November 2026; for the builds on the other machines the check that does not depend on the tables is the byte comparison of the lists with those of the other builder (Computation~\ref{comp:d4list}). On 19 November 2026 the literature agent, the author of the other list builder, read the programs of this builder against the report and tested them (\file{literature/solvers-integer-ranges-level4-reading.md}; a check by a second agent; its tests were not repeated by us; Appendix~\ref{app:B}, Section~\ref{sec:B:d4list}). It confirms S9 and S10 and finds S11 wider than the report says: with a cut file for one of several of the smaller tables the program ended with exit status 0 and its usual summary line and found fewer leaves or none, with the numbers of roots and of tasks unchanged. So the fields of the logs cannot show a damaged table; the byte comparison of the lists can.
\end{itemize}
\noindent Further outcomes of these tests. A thread count of 0, a negative one or one that is not a number is refused by the OpenMP runtime with a warning, and the default is used; with 1, 300 and 2{,}000 threads the root lines of the test run are the same in every field that does not depend on the thread schedule. A list file that does not exist ends the program with a stop and without a log; an output directory that does not exist ends it with a memory fault and without a result. Logs that are cut, empty or missing were refused by the acceptance scripts in each of eleven cases. Version 7.3 stops if the number of the tasks that it searched differs from the number that it counted (line 1363 of its source; read from the code by the author); the earlier versions have one loop over all tasks. The report proposes changes of the programs for the list of errata (its Section 12.4); no published program was changed.
```

**Source of the new facts:** (c), (d). `solvers/integer-ranges.md`, version 2, Section 0 (S7 to S11), Section 12 (order of the orchestrator; "All tests ran on my machine with the released binaries"), Section 12.1 (quote "No run behind a claim is affected"; items 1 to 6; "I know of no way this happened"), Section 12.2 (tables; "Version 7.3 stops with FATAL first-level task bookkeeping ... (line 1363) [C]"), Section 12.3, Section 12.4. Members `deg1.out`, `deg2.out`, `deg5.out`, `d4_work_fields.out`, `work_fields.out` (opened). 1,595,515 leaf lines: status log, entry of 00:26 UTC, item (4) ("0 malformed lines among the 1,595,515 leaf lines of the four builds"); it is the sum 1,097,725 + 177,938 + 93,656 + 226,196 of `d4_work_fields.out`. Rebuild of the tables on 18 November: Section 7.1 and `tables/tables.out` of `solvers/c1-d4search-rerun.zip`. Second reading: `literature/solvers-integer-ranges-level4-reading.md` (literature agent, 19 November 2026, 01:02 UTC; 9,521 bytes, sha256 780a0f41c4ed77ff43452cde9fb07e048add4586d980b4e8749e6cd45ab29216, recomputed; opened by me; its tests not repeated by me), Sections 2 and 3 (S9, S10 confirmed; S11 wider; the counts of the four builds; "none of the 1,595,515 leaf lines of the four builds fails my tests").

### R47. `aC-search.tex`: Section sec:C:evidence, list "What is not covered", item on the integer ranges

**Old:**

```
The places S1 to S6 are not refused by the programs; for the runs of this paper they are excluded by the stored logs, by the form of the lists and by the values of the runs, and not by a test of the search program or of the acceptance. Degenerate options and inputs are not treated in version 1 of the report.
```

**New:**

```
The places S1 to S11 are not refused by the programs; for the runs of this paper they are excluded by the stored logs, by the form of the lists and by the values of the runs, and not by a test of the search program or of the acceptance. In particular no acceptance script compares the number of the list members that the program read, or its number of roots, with the list (S1, S7); that comparison was made by the author of the programs, and for the number of lines of the list of run K by the orchestrator. The tests with degenerate options and inputs are tests of the author of the programs.
```

**Source of the new facts:** (c), (d). As above.

### R48. `aC-search.tex`: Provenance paragraph of Section sec:C:evidence: the sentences on the report on the integer ranges

**Old:**

```
The paragraph on the integer ranges and Table~\ref{tab:C:lists} follow \file{solvers/integer-ranges.md}, version 1 (Sections 0 to 7, 9 and 11), and the outputs \file{run_list_table.out}, \file{run_maxima.out} and \file{bits_runs.out} in \file{solvers/integer-ranges-files.zip}; sizes and hashes are in Table~\ref{tab:C:sources}. Section 10 of the report corrects three statements of an earlier message of its author to the orchestrator (a counter that was a sum over four pieces; the number of its tests; the outcome of a list line with a short string); the numbers used here are those of the report. Version 2 of the report was not in the folder when this was written.
```

**New:**

```
The paragraph on the integer ranges and Table~\ref{tab:C:lists} follow \file{solvers/integer-ranges.md}, version 2 (Sections 0 to 7, 9, 11 and 12), the outputs \file{run_list_table.out}, \file{run_maxima.out} and \file{bits_runs.out} in \file{solvers/integer-ranges-files.zip}, and the outputs \file{run_list_table2.out}, \file{work_fields.out}, \file{d4_work_fields.out}, \file{deg1.out}, \file{deg2.out}, \file{deg5.out} and \file{osctab.out} in \file{solvers/integer-ranges-files-2.zip}; sizes and hashes are in Table~\ref{tab:C:sources}. The paragraph was first written from version 1 of the report (18 November 2026; 48{,}931 bytes, sha256 \sha{c8f0231c\ldots f8c3}), which is no longer in the folder, and was brought to version 2 on 19 November 2026. The head of version 2 lists what is new and what is corrected and says: ``Everything else is the text of version 1.'' The orchestrator's record of version 2, with its own count of the lines of the list of run K, is the entry of 19 November 2026, 00:26 UTC, of \file{STATUS-log-continued.md}. Section 10 of the report corrects six earlier statements of its author: three of a message to the orchestrator (a counter that was a sum over four pieces; the number of its tests; the outcome of a list line with a short string); two of version 1 of the report (it had named the list builds as the runs of its program for Claim~\ref{C:H4}, and it had said that Claim~\ref{C:lists} uses no program of its author, while the table $\varphi$ of Computation~\ref{comp:C:phi} is made by one); and one of the documentation of the list builder (Appendix~\ref{app:B}). The numbers used here are those of the report.
```

**Source of the new facts:** (f), (g). `solvers/integer-ranges.md`, version 2, head (quote "Everything else is the text of version 1."; sha256 of version 1), Section 10 (corrections 1 to 6). Version 1: bytes and sha256 as in BASE (Table tab:C:sources) and as the head of version 2 states the sha256.

### R49. `aC-search.tex`: Section sec:C:runs, item "Version 3" of the list of versions

**Old:**

```
\file{solvers/integer-ranges.md}, version 1, Section 3; by the same section
```

**New:**

```
\file{solvers/integer-ranges.md}, version 2, Section 3; by the same section
```

**Source of the new facts:** (f). Section 3 of version 2: "Gamma may be any fraction between 224 and 294.7 with denominator up to 4,096 (line 652 of version 3); the largest 128-bit expression then has 116 bits at the guard".

### R50. `aC-search.tex`: Paragraph "What was run" of run K and the paragraph of run J: two citations of Section 9.1 (2 occurrences)

**Old:**

```
(\file{solvers/integer-ranges.md}, version 1, Section 9.1)
```

**New:**

```
(\file{solvers/integer-ranges.md}, version 2, Section 9.1)
```

**Source of the new facts:** (f). Section 9.1 of version 2, last paragraph: 204.6 (root 402) in run K, 237.0 in its control job, 194.8 in run J; "rootOsc is printed to 4 decimals, which moves the numbers by at most 0.03".

### R51. `aC-search.tex`: Text after Computation comp:C:tauM: the header fields of the list runs

**Old:**

```
The header of each of the 16 logs of the stored list run and of each of the two threshold runs states
```

**New:**

```
The header of each of the 16 logs of each of the two list runs and of each of the two threshold runs states
```

**Source of the new facts:** (a). `solvers/integer-ranges.md`, version 2, Section 4; `run_list_table2.out`.

### R52. `aC-search.tex`: Same paragraph: citation

**Old:**

```
\file{solvers/integer-ranges.md}, version 1, Sections 4 and 9.1). Each was made twice
```

**New:**

```
\file{solvers/integer-ranges.md}, version 2, Sections 4 and 9.1). Each was made twice
```

**Source of the new facts:** (f). Section 9.1: 200.9 in the list run of C4, 216.1 in its threshold runs.

### R53. `aC-search.tex`: Same paragraph: after the sha256 of the orbit file (the second list run)

**Old:**

```
27c51548}). The list run treated
```

**New:**

```
27c51548}). The logs and the 16 leaf files of the second list run are in the folder since 18 November 2026, published by the orchestrator unchanged from 12 November 2026. For version 2 of its report (19 November 2026) the author of the program compared them with the first run: 0 of the 4{,}185 root lines differ in a field that does not depend on the thread schedule, and the leaf files of the two runs are the same set of 119{,}610 lines (\file{solvers/integer-ranges.md}, version 2, Section 12.3, with the output \file{work_fields.out}; a comparison by the author of the program, not by a second agent). The list run treated
```

**Source of the new facts:** (a). As for the template of Claim C4. "published by the orchestrator unchanged from 12 November": Table J.C4 of BASE and `solvers/integer-ranges.md`, version 2, Section 4 ("published by the orchestrator on 18 November").

### R54. `aC-search.tex`: Text after Computation comp:C:tau4760: citation

**Old:**

```
\file{solvers/integer-ranges.md}, version 1, Sections 3, 4 and 9.1). List:
```

**New:**

```
\file{solvers/integer-ranges.md}, version 2, Sections 3, 4 and 9.1). List:
```

**Source of the new facts:** (f). Section 3 (penmaxm=13; penByM 5 to 13), Section 4 (1972, 291), Section 9.1 (468.0).

### R55. `aC-search.tex`: Section sec:C:sources: sentence before Table tab:C:sources

**Old:**

```
with their sizes in bytes and sha256 values as read on 18 November 2026.
```

**New:**

```
with their sizes in bytes and sha256 values as read on 18 November 2026; the rows of the report on the integer ranges, of its second archive, of the archive of the rerun for Claim~\ref{C:H4} of the second list run at 4740 and of the second reading of the literature agent are as read on 19 November 2026.
```

**Source of the new facts:** (f).

### R56. `aC-search.tex`: Table tab:C:sources: the row of the report (version 1 to version 2) and the label of the row of its first archive

**Old:**

```
\path{solvers/integer-ranges.md} (version 1)&48{,}931&\texttt{c8f0231cee7da3c3c9a115d71645fcdc\allowbreak 002ce2dcbd80b2aa02b2245c6c03f8c3}\\
\path{solvers/integer-ranges-files.zip} (programs and outputs of that report)&
```

**New:**

```
\path{solvers/integer-ranges.md} (version 2)&96{,}204&\texttt{611055d3703387237161ebe6c5532cb1\allowbreak 44c6194879cf77e874a210bd922b01b1}\\
\path{solvers/integer-ranges-files.zip} (programs and outputs of that report, from its version 1)&
```

**Source of the new facts:** (f). `sha256sum` and `wc -c` of the file in the folder, 19 November 2026: 96,204 bytes, 611055d3703387237161ebe6c5532cb144c6194879cf77e874a210bd922b01b1.

### R57. `aC-search.tex`: Table tab:C:sources: three new rows after the row of the first archive

**Old:**

```
587b62b80b9c8bde440e34d4398fca2c}\\
```

**New:**

```
587b62b80b9c8bde440e34d4398fca2c}\\
\path{solvers/integer-ranges-files-2.zip} (programs and outputs added by its version 2)&46{,}324&\texttt{f27371b834a4805a88f6dd2f6b128591\allowbreak 4e6260f83e746db313e2aaefd93cb685}\\
\path{solvers/c1-d4search-rerun.zip} (the rerun of the runs of the list builder for Claim~\ref{C:H4}, with its logs)&367{,}548&\texttt{cc5dc9819494f2814074baa4461d8e53\allowbreak 6f65bbc75e70dcf1f9dc3562cd516198}\\
\path{literature/solvers-integer-ranges-level4-reading.md} (second reading of the part of that report on the list builder)&9{,}521&\texttt{780a0f41c4ed77ff43452cde9fb07e04\allowbreak 8add4586d980b4e8749e6cd45ab29216}\\
```

**Source of the new facts:** (f). Recomputed: 46,324 bytes, f27371b834a4805a88f6dd2f6b1285914e6260f83e746db313e2aaefd93cb685; 367,548 bytes, cc5dc9819494f2814074baa4461d8e536f65bbc75e70dcf1f9dc3562cd516198. Third new row: 9,521 bytes, 780a0f41c4ed77ff43452cde9fb07e048add4586d980b4e8749e6cd45ab29216, recomputed.

### R58. `aC-search.tex`: Table tab:C:sources, "Files of the runs": new row for the second list run

**Old:**

```
04b2cc31a9c8bd07f528c2bf2c4194c7}\\
```

**New:**

```
04b2cc31a9c8bd07f528c2bf2c4194c7}\\
\path{solvers/runs/d5_tau4740_1_f4740_1_g589_2_list_run2_orchestrator.zip}&769{,}607&\texttt{bc21189e8f58cf9f42ac9e6afd3c42a5\allowbreak 20ed8aab5f615aea9117cf305dd2076d}\\
```

**Source of the new facts:** (a), (f). Recomputed: 769,607 bytes, bc21189e8f58cf9f42ac9e6afd3c42a520ed8aab5f615aea9117cf305dd2076d.

### R59. `aB-inputs.tex`: Section sec:B:H4, "Evidence, and its limits", item "The second program": the leaf counts at three floors

**Old:**

```
The documentation of the program states ``leaf counts at three floors equal to'' those of the literature agent's program.
```

**New:**

```
The documentation of the program states ``leaf counts at three floors equal to'' those of the literature agent's program. It names neither the floors nor the counts. By a rerun of its author (described next) they are the floors 4820, 4804 and 4788, that is $L=40$, 56 and 72, with 13, 14 and 93 roots and $6{,}728$, $530{,}680$ and $16{,}671{,}664$ complete partitions reached, the numbers of the three runs of \texttt{d4bb} given above; in the words of its author this is ``a comparison of counts made with knowledge of the other program's numbers, not a blind one''.
```

**Source of the new facts:** (e), (a). `solvers/integer-ranges.md`, version 2, Section 7.1, paragraph "Check (iii)" with its table, and Section 10, correction 6 (b). Members `new/Q_4820_framebound.log`, `new/S_4804_framebound.log`, `new/U_4788_framebound.log` of `solvers/c1-d4search-rerun.zip` (opened): roots 13, 14, 93; "exactly scored leaves" 6728, 530680, 16671664. The numbers of d4bb: the item "The program and its runs" of BASE.

### R60. `aB-inputs.tex`: Same item: the sentences that named the list builds as the runs of the claim (taken over from version 1 of the audit)

**Old:**

```
In a report of 18 November 2026 on the integer ranges of its programs (\file{solvers/integer-ranges.md}, version 1, sha256 \sha{c8f0231c\ldots f8c3}, Section 7; an audit by the author of the program, not a check by a second agent) the solvers agent names, as the runs of this program for the present claim, its two list builds of Section~\ref{sec:B:d4list}, and states as measured from their logs that the best leaf evaluated in each build has $\Nt=11{,}475{,}615{,}744$, that is $h=4788$. Its verdict on the integer ranges of the program is ``exact in the runs of the claims, with margin''.
```

**New:**

```
The runs of 11 November 2026 behind the statement of the solvers agent have no stored log ([GAP 2] below). In its report on the integer ranges of its programs (\file{solvers/integer-ranges.md}, version 2 of 19 November 2026, sha256 \sha{611055d3\ldots 01b1}, Sections 7 and 7.1; an audit by the author of the program, not a check by a second agent) the solvers agent says what exists of these runs and reports their repetition. \emph{The repetition is a rerun by the author of the program, on the machine of the first runs. It is not the run of record, and it is not a check by a second agent.} It was made on 18 and 19 November 2026 with the published source, and every log, leaf file and orbit file of it is in \file{solvers/c1-d4search-rerun.zip}. The logs named here were read for this appendix. With the rules R1, R4 and R2$'$ off, the log of the run at the floor 4788 (\file{new/E_noreductions_4788.log}) states 93 roots, $4{,}024$ tasks, $376{,}326{,}412$ nodes, $925{,}586$ complete partitions scored and 0 leaves above the floor, and the log of the run at the floor 4787 (\file{new/D_noreductions.log}) states 93 roots, $4{,}024$ tasks, $481{,}162{,}534$ nodes, $1{,}306{,}532$ complete partitions scored and 832 leaves above the floor. In both logs the best leaf scored has $\Nt=11{,}475{,}615{,}744$, that is $h=4788$. With the three rules on, the log of the run at the floor 4787 (\file{new/A_default.log}) states 539 roots, $23{,}760$ tasks, $18{,}006{,}610$ nodes and 388 leaves above the floor. The output \file{c1.out} of the script of these runs states the exit status 0 and 155, 193 and 5 seconds for the three runs, and for the leaves of each of the two runs at 4787 the line of the orbit program with ``11 orbits, 250880 labelled partitions'' and ``consistency ok''. The logs of the program do not print the number of threads; the head of \file{c1.out} states ``threads: 4'', which the script takes from the number of processors of the machine. No acceptance script reads these logs. By the report, ``without reductions'' in the statement of the documentation means without the rules R1, R4 and R2$'$; the choice of the root and the bounds are on in every run. Version 1 of the report (18 November 2026, sha256 \sha{c8f0231c\ldots f8c3}) had named, as the runs of this program for the present claim, the list builds of Section~\ref{sec:B:d4list}, and an earlier state of this appendix said so. Version 2 withdraws this (its Section 10, correction 4): these builds treat pair-free partitions only, with every reduction. What they show is the statement for pair-free partitions: as measured by the author from their logs, the best leaf evaluated in each build has $\Nt=11{,}475{,}615{,}744$. The verdict of the report on the integer ranges of the program is ``exact in the runs of the claims, with margin''.
```

**Source of the new facts:** (a), (g), (e). `solvers/integer-ranges.md`, version 2, Section 7 (paragraph "Runs"; verdict), Section 7.1 (what exists; the repetition; "without reductions"), Section 10 (corrections 4 and 6). Values: members `new/E_noreductions_4788.log`, `new/D_noreductions.log`, `new/A_default.log`, `c1.out` ("exit=0 seconds=155", "exit=0 seconds=193", "exit=0 seconds=5"; "d4canon: exit=0 total: 11 orbits, 250880 labelled partitions (from 832 input leaves); consistency ok" and the same with 388 input leaves; head "threads: 4") of `solvers/c1-d4search-rerun.zip`, opened by me. sha256 of version 2: recomputed.

### R61. `aB-inputs.tex`: Section sec:B:H4, "Not covered", item [GAP 2] (restated; the mark stays)

**Old:**

```
\item \textbf{[GAP 2]} The folder of the project holds the solvers agent's statement of its computation of $\max H_4$ (in three configurations) but no log file of these runs; the logs of its list runs are there, and by the report of its author named above the best leaf in them has the value 4788. By a message of 18 November 2026 passed on by the orchestrator, the author of the program is running the three configurations again with the output kept and will publish the logs. They were awaited when this draft was closed; when they are in the folder, they are to be cited here as a second run of these configurations.
```

**New:**

```
\item \textbf{[GAP 2]} For the solvers agent's computation of $\max H_4$ of 11 November 2026, which is the computation that its documentation reports, the folder of the project holds no log, no command line and no record of the options (statement of its author). It holds 19 leaf and orbit files of these runs with their modification times, among them the file with the 832 leaves. Since 19 November 2026 the folder holds the logs of a rerun of these configurations by the author of the program (\file{solvers/c1-d4search-rerun.zip}; item ``The second program'' above), and by the report of the author every file of 11 November is reproduced by the rerun as a set of lines. The mark stays for what remains: the runs of record have no stored log; the rerun was made by the author of the program, on the same machine and with the same tables of level 3; and the report of a second agent on the rerun that we found, that of the literature agent of 19 November 2026 (\file{literature/solvers-integer-ranges-level4-reading.md}), covers the program as a text and three other runs: that agent read the source, ran again the runs at the floors 4820, 4804 and 4788 with the frame bound alone and found the numbers of their logs, and it did not run the configurations with the 832 leaves.
```

**Source of the new facts:** (a). `solvers/integer-ranges.md`, version 2, Section 7.1 ("No log, no command line, no record of the options"; 19 files; "Every file is reproduced as a set of lines by the published program"; the tables are "byte-identical to the files of 11 November which every run above used"), Section 12.3 ("Claim C1. The runs of 11 November have no stored log, so there is no field to read"). "we found no report of a second agent": the folder at 00:45 UTC on 19 November 2026 has no document on the rerun other than the audit and the entry of 00:26 UTC of the status log, which records it. Second reading: `literature/solvers-integer-ranges-level4-reading.md` (literature agent, 19 November 2026, 01:02 UTC; 9,521 bytes, sha256 780a0f41c4ed77ff43452cde9fb07e048add4586d980b4e8749e6cd45ab29216, recomputed; opened by me; its tests not repeated by me), Sections 1 and 5. The sentence of the earlier draft of this replacement ("we found no report of a second agent") was true until 01:02 UTC.

### R62. `aB-inputs.tex`: Section sec:B:d4list, evidence, item "The integer ranges of the second builder, examined by its author": head

**Old:**

```
In its report of 18 November 2026 (\file{solvers/integer-ranges.md}, version 1, Section 7; an audit by the author of the programs, not a check by a second agent; the structure agent is to read it against the source) the solvers agent examined
```

**New:**

```
In its report on the integer ranges of its programs (\file{solvers/integer-ranges.md}, version 2 of 19 November 2026, Sections 7 and 12; an audit by the author of the programs, not a check by a second agent; on 19 November 2026 the literature agent read this part of the report against the sources and tested it, see the end of this item) the solvers agent examined
```

**Source of the new facts:** (f). Section 7 keeps its number; Section 12 (12.2, 12.3) has the new tests and the fields of the builds. Second reading: `literature/solvers-integer-ranges-level4-reading.md` (literature agent, 19 November 2026, 01:02 UTC; 9,521 bytes, sha256 780a0f41c4ed77ff43452cde9fb07e048add4586d980b4e8749e6cd45ab29216, recomputed; opened by me; its tests not repeated by me).

### R63. `aB-inputs.tex`: Same item: end (the places S9, S10, S11 of the list builder)

**Old:**

```
for the two builds this is excluded by the counts above and by the byte comparison with the first builder.
```

**New:**

```
for the two builds this is excluded by the counts above and by the byte comparison with the first builder. Version 2 of the report adds tests with degenerate inputs and three more limits (the places S9 to S11 of Appendix~\ref{app:C}, Section~\ref{sec:C:evidence}), each found by the author of the programs. The two orbit programs report success on an empty or missing leaf file and accept a file that is cut at the end of a line, and no script compares the number of leaves that the orbit program read with the logs of the shards; the comparison is the one of the author given above. On a leaf line whose string is too short the orbit program can write an orbit that does not exist and print ``consistency ok'' (14 of the 16 runs of the test); by a check of the author, line by line, every leaf line of the builds has three fields and a string of 30 block numbers. The search program maps the table files of level 3 into memory without a test of their sizes, and the shard logs carry no sha256 of the tables; on the machine of the author the tables have the expected sizes and are byte-identical to a rebuild of 18 November 2026 (logs in \file{solvers/c1-d4search-rerun.zip}), and for the builds on the other machines the check that does not depend on the tables is the byte comparison with the first builder. A shard index outside its range gives a summary line with 0 nodes and the exit status 0; the script that checks the shards requires every index exactly once, and the smallest number of nodes of a shard is $3{,}392{,}250{,}792$ in the build at the floor 4720 and $757{,}336{,}195$ in the build at the floor 4740. \emph{Second reading.} On 19 November 2026 the literature agent, the author of the first builder, read the five programs of the second builder and of its tables in full against version 2 of the report and tested them (\file{literature/solvers-integer-ranges-level4-reading.md}; a check by a second agent; its tests were not repeated by us). It agrees with the verdict of the author. With a script of its own it found the numbers of the shard logs, of the leaf files and of the orbit program of the builds as the author states them, no malformed line among the leaf lines, and the lists of the second builder byte for byte equal to the pair-free lines above the floor of its own lists. It reports two things that the report of the author does not say. First, the 16 shard logs of the build of the second builder at the floor 4750 were not written by the published program: their first line lacks the field \texttt{coupled=}, which by the reader the published source always prints (we read the 16 first lines: none has the field; the orchestrator found the same). In the words of the reader, ``the audit's reading of the source does not cover this build''. The orbit file of that build is the list of the floor 4750, the input of the searches of Computation~\ref{comp:H5}. For that build there are the byte comparison of its list with the list of the first builder and one shard of 16 that the reader ran again with the published program, with ``every line equal but the first''. Second, a table file of level 3 that is cut short can, for several of the smaller tables, give exit status 0, the usual summary line and fewer leaves or none, with the numbers of roots and of tasks unchanged; so the fields of the shard logs cannot show a damaged table, and the byte comparison of the lists can.
```

**Source of the new facts:** (d). `solvers/integer-ranges.md`, version 2, Section 0 (S9, S10, S11), Sections 12.2 and 12.3; members `d4_work_fields.out`, `deg5.out`, `deg6.out` (opened), as for the template of Claim C3. Second reading: `literature/solvers-integer-ranges-level4-reading.md` (literature agent, 19 November 2026, 01:02 UTC; 9,521 bytes, sha256 780a0f41c4ed77ff43452cde9fb07e048add4586d980b4e8749e6cd45ab29216, recomputed; opened by me; its tests not repeated by me), Result and Sections 2, 3. Read by me: the 16 first lines of the shard logs of `solvers/lists/d4_list_f4750.zip` (no field "coupled="). Orchestrator: `STATUS-log-3.md`, entry of 2026-11-19, 01:05 UTC. That the orbit file of the build at 4750 is the list of the floor 4750 of the paper: BASE, table of files of Appendix B (`orbits.txt` in `d4_list_f4750.zip`, 106,076 bytes, f7e39288...7227) and the sentence "The first 1,972 lines (floor 4750, sha256 f7e39288...7227) ... are the inputs of the searches of Computation comp:H5".

### R64. `aB-inputs.tex`: Section sec:B:d4list, "What the evidence does not cover", item on the second builder: the table of level 3

**Old:**

```
For its table of level 3 there is the statement of its documentation only, and the statement of the same audit that the table program reads no input and checks its counts against the Bell numbers.
```

**New:**

```
For its table of level 3 there are the statement of its documentation, the statement of the same audit that the table program reads no input and checks its counts against the Bell numbers, and, since 19 November 2026, the logs of a rebuild by the author on its own machine, which is a rerun, and the report of the literature agent that it wrote the tables with the published programs on its machine, with the sha256 values of the rebuild of the author, and that the table of the values equals its own table of level 3 in all $190{,}899{,}322$ values: the runs of 11 November 2026 that made the tables have no stored log, and the shard logs of the builds carry no sha256 of the tables that the shards read. The 16 shard logs of its build at the floor 4750 were not written by the published program (finding of the literature agent, in the item on the integer ranges above), so that no reading of the source covers that build.
```

**Source of the new facts:** (a), (d). `solvers/integer-ranges.md`, version 2, Section 7.1, paragraph "The level-3 tables"; Section 12.1, item 4 ("The shard logs of the list builds record no hash of the tables"); Section 13, point 2. Second reading: `literature/solvers-integer-ranges-level4-reading.md` (literature agent, 19 November 2026, 01:02 UTC; 9,521 bytes, sha256 780a0f41c4ed77ff43452cde9fb07e048add4586d980b4e8749e6cd45ab29216, recomputed; opened by me; its tests not repeated by me), Section 1 (the tables) and Section 3 (the build at 4750).

### R65. `aB-inputs.tex`: Provenance paragraph of Section sec:B:H4: the second program

**Old:**

```
Second program: \file{solvers/README.md}, Sections 3 (``Checks done'') and 6; code \file{solvers/solvers-code.zip} (sha256 \sha{0c6e33d6\ldots0be4}).
```

**New:**

```
Second program: \file{solvers/README.md}, Sections 3 (``Checks done'') and 6; code \file{solvers/solvers-code.zip} (sha256 \sha{0c6e33d6\ldots0be4}). The state of its runs of 11 November 2026 and their rerun: \file{solvers/integer-ranges.md}, version 2 (sha256 \sha{611055d3\ldots 01b1}), Sections 7 and 7.1, Section 10 (corrections 4 and 6) and Section 12.3; \file{solvers/c1-d4search-rerun.zip} (sha256 \sha{cc5dc981\ldots 6198}), members \file{README.txt}, \file{c1.out}, \file{c1c.out}, \file{old/MTIMES.txt} and the logs named in the text. A report of a second agent on the program and on three runs of the rerun: \file{literature/solvers-integer-ranges-level4-reading.md} (literature agent, 19 November 2026; sha256 \sha{780a0f41\ldots 9216}), Sections 1 and 5.
```

**Source of the new facts:** (f). Hashes recomputed. sha256 of the second reading recomputed.

### R66. `aB-inputs.tex`: Provenance paragraph of Section sec:B:d4list: the audit of the second builder

**Old:**

```
\file{solvers/integer-ranges.md}, version 1 (sha256 \sha{c8f0231c\ldots f8c3}), Section 7, with the output \file{d4_maxima.out} in \file{solvers/integer-ranges-files.zip} (sha256 \sha{3eaff5d4\ldots ca2c}).
```

**New:**

```
\file{solvers/integer-ranges.md}, version 2 (sha256 \sha{611055d3\ldots 01b1}), Sections 7 and 12, with the output \file{d4_maxima.out} in \file{solvers/integer-ranges-files.zip} (sha256 \sha{3eaff5d4\ldots ca2c}) and the outputs \file{d4_work_fields.out}, \file{deg5.out} and \file{deg6.out} in \file{solvers/integer-ranges-files-2.zip} (sha256 \sha{f27371b8\ldots b685}). The second reading of that report for the programs of the second builder: \file{literature/solvers-integer-ranges-level4-reading.md} (literature agent, 19 November 2026; sha256 \sha{780a0f41\ldots 9216}), with its scripts and outputs in \file{literature/solvers-integer-ranges-level4-reading-tests.zip} (sha256 \sha{d12f330a\ldots 1d29}); the entry of 19 November 2026, 01:05 UTC, of the status log (\file{STATUS-log-3.md}); the first lines of the 16 shard logs of \file{solvers/lists/d4_list_f4750.zip}, read by us.
```

**Source of the new facts:** (f). Hashes recomputed. Second reading: 9,521 bytes, 780a0f41c4ed77ff43452cde9fb07e048add4586d980b4e8749e6cd45ab29216; its archive: 38,777 bytes, d12f330aebab6b305321f215495d13b107ca632448a5ddd307e9ef3a6b371d29; both recomputed.

### R67. `s7-claims.tex`: Claim C1 (C:H4), part (c), "A second program": the sentence on the missing log

**Old:**

```
For the runs of this statement the project's folder holds the statement of its author and the program, and no log; by a message of 18 November 2026 passed on by the orchestrator, its author is running the three configurations again with the output kept, and these logs were awaited when this draft was closed.
```

**New:**

```
For the runs of this statement, which were made on 11 November 2026, the project's folder holds the statement of their author, the program and 19 leaf and orbit files with their modification times, and no log and no command line. On 18 and 19 November 2026 the author repeated the runs with the published program on the same machine, with every log kept. This is a rerun by the author; it is not the run of record and not a second agent's check. Its logs state, with the three reduction rules of the program off: at the floor 4788, 93 roots, 376{,}326{,}412 nodes and no leaf above the floor; at the floor 4787, 93 roots, 481{,}162{,}534 nodes and 832 leaves above the floor, all with the value 4788, in 11 orbits with 250{,}880 partitions; each run ended with exit status 0 (Appendix~\ref{app:J}). By the same rerun the three floors of the leaf counts are 4820, 4804 and 4788, and the counts are the 6{,}728, 530{,}680 and 16{,}671{,}664 complete partitions that the logs of the literature agent's program state.
```

**Source of the new facts:** (a), (e). As for the template of Claim C1 and for Appendix B: `solvers/integer-ranges.md`, version 2, Section 7.1; members `new/E_noreductions_4788.log`, `new/D_noreductions.log` (line "13440*H_4 = 4788.000000 : 832 leaves"), `new/D_noreductions.orbits.log`, `c1.out`, `c1c.out` of `solvers/c1-d4search-rerun.zip`.

### R68. `s7-claims.tex`: Claim C1, same part: the sentence on the stored logs of the list builds (correction 4 of the audit)

**Old:**

```
The stored logs of this program are those of its two list builds of Claim~\ref{C:d4}. By a report of its author on the integer ranges of its programs (18 November 2026; an audit by the author of the programs, not a second agent's check), the best leaf that these logs record has the value 4788 in both builds,
```

**New:**

```
The stored logs of this program from runs of record are those of its list builds of Claim~\ref{C:d4}, which treat pair-free partitions only and are not runs of the present statement. By a report of its author on the integer ranges of its programs (version 2 of 19 November 2026; an audit by the author of the programs, not a second agent's check), the best leaf that these logs record has the value 4788 in the builds at the floors 4720 and 4740,
```

**Source of the new facts:** (g). `solvers/integer-ranges.md`, version 2, Section 7 (paragraph "Runs") and Section 10, correction 4.

### R69. `s7-claims.tex`: Claim C1, "Not covered"

**Old:**

```
a log of the solvers agent's runs with the 832 leaves, and a reading of the integer ranges of its program by a second agent;
```

**New:**

```
a stored log of the solvers agent's runs of record with the 832 leaves (the logs that exist are those of the rerun by the author) and a run by a second agent of the configurations of that rerun with the 832 leaves (on 19 November 2026 the literature agent read the source of the program, agreed with the verdict of its author on the integer ranges, and ran three other runs of the rerun again; Appendix~\ref{app:B}, Section~\ref{sec:B:H4});
```

**Source of the new facts:** (a). Second reading: `literature/solvers-integer-ranges-level4-reading.md` (literature agent, 19 November 2026, 01:02 UTC; 9,521 bytes, sha256 780a0f41c4ed77ff43452cde9fb07e048add4586d980b4e8749e6cd45ab29216, recomputed; opened by me; its tests not repeated by me), Result, Section 1 and Section 5.

### R70. `s7-claims.tex`: Claim C2 (C:H5), "Not covered": the wrong inputs of the solvers agent's engine

**Old:**

```
a list that cannot be read from some line on is taken as a shorter list, and one option of version 3 has no upper limit), which the stored logs exclude for these runs (the header fields above; the option had the value 13),
```

**New:**

```
a list that cannot be read from some line on, an empty list and a list that is cut at the end of a line are taken as a shorter list and searched with a complete log, and one option of version 3 has no upper limit), which the stored logs exclude for these runs (the header fields above, which no acceptance script compares with the list and which the author of the engine compared with it; the option had the value 13),
```

**Source of the new facts:** (c). `solvers/integer-ranges.md`, version 2, Sections 0 (S1, S7), 4 (rows C2), 12.2 (version 3), 12.3.

### R71. `s7-claims.tex`: Claim C3 (C:d4), "Not covered": the solvers agent's builder (the clause "was not read by the literature agent" included)

**Old:**

```
the solvers agent's builder was not read by the literature agent, for its level-3 table there is its author's statement only, and the integer ranges of its programs were examined by their author only (verdict ``exact in the runs of the claims, with margin''; its orbit program does not test the form of the lines that it reads, against which stand the counts above and the byte comparison);
```

**New:**

```
the solvers agent's builder was read by the literature agent only on 19 November 2026, after the builds and the comparisons (it agrees with the verdict of the author on the integer ranges, ``exact in the runs of the claims, with margin''); for its level-3 table there are its author's statement, the logs of a rebuild by the author of 18 November 2026 (a rerun) and the report of the literature agent that it wrote the tables again with the published programs, with the same sha256 values; no reading of a source covers its build at the floor 4750, whose 16 shard logs, by a finding of the literature agent, were not written by the published program (for that build there are the byte comparison of its list and one shard of 16 that the literature agent ran again with the published program); and its behaviour on degenerate inputs was examined by its author and tested again by the literature agent (its orbit program does not test the form of the lines that it reads and reports success on an empty input, no script compares the number of leaves that it read with the logs of the shards, its search program maps the tables of level 3 without a test of their sizes and records no hash of them, and by a test of the literature agent a table file that is cut short can give fewer leaves or none with exit status 0 and the usual log; against this stand the counts above, a check of every leaf line by the author and by the literature agent, and the byte comparison);
```

**Source of the new facts:** (d), (a). `solvers/integer-ranges.md`, version 2, Section 0 (S9, S10, S11), Sections 7.1, 12.3. Second reading: `literature/solvers-integer-ranges-level4-reading.md` (literature agent, 19 November 2026, 01:02 UTC; 9,521 bytes, sha256 780a0f41c4ed77ff43452cde9fb07e048add4586d980b4e8749e6cd45ab29216, recomputed; opened by me; its tests not repeated by me), Result and Sections 1 to 3. The clause of BASE "the solvers agent's builder was not read by the literature agent" is no longer true: the reader "read the five sources in full".

### R72. `s7-claims.tex`: Claim C4 (C:MAX), part (c): the bracket on the second list run

**Old:**

```
(the logs of the second are in the folder since 18 November 2026; the check by the solvers agent like run 1 was outstanding when this draft was closed)
```

**New:**

```
(the logs of the second are in the folder since 18 November 2026; by a comparison of the author of the engine in version 2 of its report (19 November 2026), 0 of the 4{,}185 root lines of the two runs differ in a field that does not depend on the thread schedule, and the leaf files are the same set of lines)
```

**Source of the new facts:** (a). `solvers/integer-ranges.md`, version 2, Section 12.3; `work_fields.out`.

### R73. `s7-claims.tex`: Claim C4, part (c): the header fields

**Old:**

```
the header of each of the 16 logs of the stored list run and of each threshold run states
```

**New:**

```
the header of each of the 16 logs of each list run and of each threshold run states
```

**Source of the new facts:** (a). `solvers/integer-ranges.md`, version 2, Section 4.

### R74. `s7-claims.tex`: Claim C4, "Not covered": the wrong inputs

**Old:**

```
(Appendix~\ref{app:C}, Section~\ref{sec:C:evidence}; excluded for these runs by the header fields above and by the form of the list);
```

**New:**

```
(Appendix~\ref{app:C}, Section~\ref{sec:C:evidence}; among them an empty or cut list, which the engine takes as a shorter list and searches with a complete log; excluded for these runs by the header fields above and by the form of the list; no acceptance script compares the header fields \texttt{orbits=} and \texttt{roots=} with the list, and the comparison was made by the author of the engine);
```

**Source of the new facts:** (c). `solvers/integer-ranges.md`, version 2, Sections 0 (S7), 4, 12.2 (version 5), 12.3.

### R75. `s7-claims.tex`: Claim C5 (C:runK), "Not covered": the wrong inputs

**Old:**

```
(Appendix~\ref{app:C}, Section~\ref{sec:C:evidence}, lists six such places in the programs of the solvers agent; five of them concern the programs of this run). In particular the engine takes a list that cannot be read from some line on as a shorter list, without a message, and the log checker does not compare the number of list members that the engine read with the number of lines of the list; the header fields above exclude this for run K.
```

**New:**

```
(Appendix~\ref{app:C}, Section~\ref{sec:C:evidence}, lists eleven such places in the programs of the solvers agent, six for wrong inputs and five for degenerate ones; eight of them concern the programs of this run). In particular the engine takes a list that cannot be read from some line on, an empty list and a list that is cut at the end of a line as a shorter list, without a message, and writes a complete log; the acceptance chain accepts such logs when the companion file of the job carries the hash of the right list (tested by the author of the programs through the scripts of run K); and no acceptance script compares the header field \texttt{orbits=}, which is the number of list members that the engine read, or the header field \texttt{roots=} with the list. The comparison was made by the author of the programs, in version 2 of its report (19 November 2026), for all sixteen runs of the engine that it lists, with the result ``equal'' for each; for the list of run K the orchestrator counted the lines on its own machine: 30{,}179, the value of the headers. So the header fields above exclude this for run K.
```

**Source of the new facts:** (c). `solvers/integer-ranges.md`, version 2, Section 0 (S1 to S11; S4 concerns version 3 only, S10 and S11 the list builder: eight of eleven concern run K), Section 4 (sixteen runs, "equal"), Section 12.1 item 1, Section 12.2 (H4, H5), Section 12.3. Orchestrator: status log, entry of 2026-11-19, 00:26 UTC, item (4).

### R76. `s7-claims.tex`: Claim C5, "Not covered": last sentence before "Used by"

**Old:**

```
The integer ranges were examined by the author of the programs only; a part of its report on degenerate options and inputs (a thread count of 0, empty inputs) is announced and awaited.
```

**New:**

```
The integer ranges and the behaviour of the programs on degenerate options and inputs (a thread count of 0, empty or cut inputs, selections that select nothing) were examined by the author of the programs only, in the two versions of its report (18 and 19 November 2026).
```

**Source of the new facts:** (d). `solvers/integer-ranges.md`, version 2, head and Section 12.

### R77. `s7-claims.tex`: Claim C7 (C:runJ), "Not covered"

**Old:**

```
the wrong inputs that the programs do not refuse, and a reading of the integer ranges by a second agent, as in Claim~\ref{C:runK}.
```

**New:**

```
the wrong and the degenerate inputs that the programs do not refuse, and a reading of the integer ranges by a second agent, as in Claim~\ref{C:runK} (for run J too no acceptance script compares the header fields \texttt{orbits=} and \texttt{roots=} with the list; the author of the programs compared them: equal).
```

**Source of the new facts:** (c). `solvers/integer-ranges.md`, version 2, Section 4, rows "J, copy 1", "J, copy 2".

### R78. `s7-claims.tex`: Claim C9 (C:lists), part (c): the table phi

**Old:**

```
the table $\varphi$ of the search by three agents (the solvers agent, the structure agent, Verifier 2);
```

**New:**

```
the table $\varphi$ of the search by three agents (its producer is a program of the solvers agent, the one program of that agent behind this claim; the structure agent and Verifier 2 each computed the table again with a program of its own);
```

**Source of the new facts:** (b). `solvers/integer-ranges.md`, version 2, Sections 1, 7.1, 10 (correction 5), 13 (row C9); provenance of Computation comp:C:phi in BASE.

### R79. `s9-status.tex`: Section sec:status:single, item it:engine: the bracket on the report

**Old:**

```
(a report in version 1; an audit by the author of the programs, not a check by a second agent; the structure agent is to read it against the source).
```

**New:**

```
(a report, in its version 2 of 19 November 2026 also for degenerate options and inputs; an audit by the author of the programs, not a check by a second agent; the structure agent is to read its part on the engine against the source; its part on the list builder was read and tested by the literature agent on 19 November 2026, Appendix~\ref{app:B}, Section~\ref{sec:B:d4list}).
```

**Source of the new facts:** (f). `solvers/integer-ranges.md`, version 2, head. Second reading: `literature/solvers-integer-ranges-level4-reading.md` (literature agent, 19 November 2026, 01:02 UTC; 9,521 bytes, sha256 780a0f41c4ed77ff43452cde9fb07e048add4586d980b4e8749e6cd45ab29216, recomputed; opened by me; its tests not repeated by me), head (scope).

### R80. `s9-status.tex`: Item it:engine: the last four sentences (the places where a wrong input is not refused; the acceptance)

**Old:**

```
The report names six places where a program does not refuse a wrong input. One of them concerns the acceptance: the engine takes a list file that cannot be read from some line on as a shorter list, without a message, and the log checker does not compare the number of list members that the engine read with the number of lines of the list. For every run behind a claim the author compared the two from the published archives; they are equal in every log (Appendix~\ref{app:C}, Section~\ref{sec:C:evidence}). A part of the report on degenerate options and inputs is announced for a second version and is awaited.
```

**New:**

```
The report names eleven places: six where a program does not refuse a wrong input, and five where a program ends with a line of success although its input was empty, cut off, or selected nothing. Two of them concern the acceptance. The engine takes a list file that cannot be read from some line on, an empty file and a list that is cut at the end of a line as a shorter list, without a message, and writes a complete log. The acceptance chain accepts such logs when the companion file of the job carries the hash of the right list: in a test of the author through the scripts of run K the acceptance script printed \texttt{CLOSURE ACCEPTED} on logs whose header states \texttt{orbits=0 roots=0} (output \file{deg2.out} in \file{solvers/integer-ranges-files-2.zip}). No acceptance script compares the header field \texttt{orbits=}, which is the number of list members that the engine read, or the header field \texttt{roots=} with the list. The comparison was made by the author of the engine, from the published archives, in version 2 of its report (19 November 2026): for all sixteen engine runs that its report lists (the eleven of Table~\ref{tab:C:lists} and five supporting list runs) the two fields equal the numbers of the list in every log, and for its four builds of the level-4 lists the leaves that the shards wrote are the leaves that the orbit program read, which the literature agent counted again with a script of its own (outputs \file{run_list_table2.out}, \file{work_fields.out} and \file{d4_work_fields.out} of the same archive; Appendix~\ref{app:C}, Section~\ref{sec:C:evidence}). For run K the orchestrator counted the lines of the list on its own machine: 30{,}179, the value of the field \texttt{orbits=} in the headers (status log, entry of 19 November 2026, 00:26 UTC).
```

**Source of the new facts:** (c). `solvers/integer-ranges.md`, version 2, Section 0, Section 4, Section 12.1 (item 1), Section 12.2 (H4), Section 12.3; members `deg2.out` (block H4: "CLOSURE ACCEPTED ..." and "header of these logs: orbits=0 roots=0"), `run_list_table2.out`, `work_fields.out`, `d4_work_fields.out`. Status log, entry of 2026-11-19, 00:26 UTC, item (4): "For the runs of record the solvers agent made that comparison now (16 engine runs, 4 list builds): equal"; "My own count of the list of run K on my machine is 30,179 lines". Second reading: `literature/solvers-integer-ranges-level4-reading.md` (literature agent, 19 November 2026, 01:02 UTC; 9,521 bytes, sha256 780a0f41c4ed77ff43452cde9fb07e048add4586d980b4e8749e6cd45ab29216, recomputed; opened by me; its tests not repeated by me), Section 2 ("My count: d4canon read 1,097,725, 177,938, 93,656 and 226,196 leaves, the sums of the shard logs of the four builds").

### R81. `aB-notes.md`: Note [GAP 2]: heading

**Old:**

```
**[GAP 2] (Section B.3, "Not covered"). No log of the second program's computation of $\max H_4$.**
```

**New:**

```
**[GAP 2] (Section B.3, "Not covered"). No log of the second program's computation of $\max H_4$ of 11 November. Restated on 19 November: the logs of a rerun by its author exist since then (`solvers/c1-d4search-rerun.zip`; `solvers/integer-ranges.md`, version 2, Section 7.1); the mark stays, because the runs of record have no stored log and the rerun is by the author of the program.**
```

**Source of the new facts:** (a). A note that had become wrong.

### R82. `aB-notes.md`: Note [GAP 2]: second bullet

**Old:**

```
- I found no log file of these runs in `solvers/` (its `runs/`, `lists/`, `shards/` and `solvers-code.zip` hold the list runs and the level-5 runs).
```

**New:**

```
- I found no log file of these runs in `solvers/` (its `runs/`, `lists/`, `shards/` and `solvers-code.zip` hold the list runs and the level-5 runs). (State of 18 November. On 19 November the author published the logs of a rerun and the 19 leaf and orbit files that exist of the runs of 11 November: `solvers/c1-d4search-rerun.zip`.)
```

**Source of the new facts:** (a).

### R83. `aB-notes.md`: List (c) "Statements that I could not source", item 1

**Old:**

```
1. **Logs of the solvers agent's computation of $\max H_4$**: not in the folder (GAP 2). Source of the statement: `solvers/README.md` lines 64 and 139 only.
```

**New:**

```
1. **Logs of the solvers agent's computation of $\max H_4$ of 11 November**: not in the folder (GAP 2). Source of the statement: `solvers/README.md` lines 64 and 139. Since 19 November the folder has the logs of a rerun by the author (`solvers/c1-d4search-rerun.zip`, described in `solvers/integer-ranges.md`, version 2, Section 7.1).
```

**Source of the new facts:** (a).

### R84. `aB-notes.md`: List (c), item 2 (the second copy of the list run at 4740)

**Old:**

```
2. **The second copy of the list run at the floor 4740** (orchestrator's machine): no archive in the folder.
```

**New:**

```
2. **The second copy of the list run at the floor 4740** (orchestrator's machine): no archive in the folder when the appendix was written; since 18 November the folder has `solvers/runs/d5_tau4740_1_f4740_1_g589_2_list_run2_orchestrator.zip`, and in version 2 of its audit (19 November) the solvers agent compared it with the first copy (`solvers/integer-ranges.md`, version 2, Section 12.3: 0 of 4,185 root lines differ).
```

**Source of the new facts:** (a).

### R85. `aB-inputs.tex`: Section on Computation comp:MAX, "What the evidence does not cover", item on the second copy of run (1)

**Old:**

```
The check of this copy by the solvers agent, like that of the first copy, was outstanding when this draft was closed. Until it is in, that the two copies are identical is the statement of the status board, which names the common sha256 of the orbit file.
```

**New:**

```
The solvers agent measured this copy like the first one for version 2 of its report on its programs (\file{solvers/integer-ranges.md}, version 2 of 19 November 2026, Sections 4 and 12.3; an audit by the author of the engine, not a check by a second agent): the header of each of its 16 logs states \texttt{orbits=4185} and \texttt{roots=4185}, its summary lines add up to the tasks, the nodes and the leaves of the first copy, 0 of the $4{,}185$ root lines of the two copies differ in a field that does not depend on the thread schedule, and the leaf files of the two copies are the same set of $119{,}610$ lines. The archive holds no orbit file of the second copy; that the two orbit files are identical is the statement of the status board, which names their common sha256.
```

**Source of the new facts:** (a). `solvers/integer-ranges.md`, version 2, Section 4 (row "C4, list run 2 (orchestrator's machine)") and Section 12.3 (row "C4, list run 1 and list run 2"); member `work_fields.out`. That the archive of the second copy holds no orbit file: its 64 members are 16 files each of `shard_i.above`, `.log`, `.meta`, `.out` (listed by me).

### R86. `aC-search.tex`: Section sec:C:alg, provenance paragraph: the confirmation of the form of the test of Step 2 (erratum 35)

**Old:**

```
\file{solvers/integer-ranges.md}, version 1, 18 November 2026, sha256 \sha{c8f0231c\allowbreak ee7da3c3\allowbreak c9a115d7\allowbreak 1645fcdc\allowbreak 002ce2dc\allowbreak bd80b2aa\allowbreak 02b2245c\allowbreak 6c03f8c3}, Section 9.1:
```

**New:**

```
\file{solvers/integer-ranges.md}, version 2 of 19 November 2026, sha256 \sha{611055d3\allowbreak 70338723\allowbreak 7161ebe6\allowbreak c5532cb1\allowbreak 44c61948\allowbreak 79cf77e8\allowbreak 74a210bd\allowbreak 922b01b1}, Section 9.1, which is the text of its version 1 of 18 November 2026:
```

**Source of the new facts:** (f). Section 9.1 of version 2 ("Erratum 35 ...: confirmed", lines 1078, 1028, 886, 655, "the same text"; lines 1326, 1273, 1104, 819); the head of version 2 lists no change of Section 9. sha256 recomputed.

### R87. `aC-search.tex`: Text after Lemma lem:C:H6caps: the answer of the author

**Old:**

```
(\file{solvers/integer-ranges.md}, version 1, Section 9.3)
```

**New:**

```
(\file{solvers/integer-ranges.md}, version 2, Section 9.3)
```

**Source of the new facts:** (f). Section 9.3 of version 2: "The lemma on (H6) (a cap cannot change at a pair-root node): noted; nothing to add."

### R88. `checks/aJ-tpl-1.tex`: Claim C3, table of files (%%TABLE C3), group "The solvers agent's builder": the archive of the build at 4750 and one of its logs

**Old:**

```
M solvers/lists/d4_list_f4720.zip :: d4_f4722_orbits.txt | cut at 4722: 30{,}179 orbits
```

**New:**

```
M solvers/lists/d4_list_f4720.zip :: d4_f4722_orbits.txt | cut at 4722: 30{,}179 orbits
F solvers/lists/d4_list_f4750.zip | build at floor 4750: logs of the 16 shards, one leaf file, orbit file
M solvers/lists/d4_list_f4750.zip :: shard_0.log | log of shard 0 of that build; its first line has no field \texttt{coupled=}
```

**Source of the new facts:** The archive has 16 files `shard_i.log`, `leaves_all.txt`, `orbits.txt`, `orbits.log` (listed by me). First line of `shard_0.log` read by me.

### R89. `checks/aJ-tpl-1.tex`: Claim C3, table of files, group "Comparison and second reader": the second reading of the literature agent

**Old:**

```
F verification2/d4list-source-check-code.zip | Verifier 2's programs and logs
%%END
```

**New:**

```
F verification2/d4list-source-check-code.zip | Verifier 2's programs and logs
F literature/solvers-integer-ranges-level4-reading.md | the literature agent's second reading, of 19 November, of the part of the solvers agent's audit on its level-4 programs
F literature/solvers-integer-ranges-level4-reading-tests.zip | scripts and outputs of that reading
%%END
```

**Source of the new facts:** Both files exist in the folder; the generator prints size and sha256 (9,521 bytes, 780a0f41...9216; 38,777 bytes, d12f330a...1d29, recomputed by me).

### R90. `checks/paper_sources.txt`: last row: one new row for the second reading (placeholder; the generator fills size and sha256)

**Old:**

```
0000000000000000000000000000000000000000000000000000000000000000 0 designs/integer-ranges.md
```

**New:**

```
0000000000000000000000000000000000000000000000000000000000000000 0 designs/integer-ranges.md
0000000000000000000000000000000000000000000000000000000000000000 0 literature/solvers-integer-ranges-level4-reading.md
```

**Source of the new facts:** The provenance paragraphs of Appendix B now name the document (R65, R66).

### R91. `aB-inputs.tex`: Section sec:B:d4list, evidence, item "Two separately written programs with different rules give the same file": the statement that the literature agent did not read the source of d4search

**Old:**

```
for four shards of the build at the floor 4720.
```

**New:**

```
for four shards of the build at the floor 4720. (That statement is earlier than its second reading of 19 November 2026, for which it read the source in full; see the item on the integer ranges of the second builder in this list.)
```

**Source of the new facts:** `literature/solvers-integer-ranges-level4-reading.md`, Section 1: "I read the five sources in full (686 lines ...)".

## 4. Proposed rows for the list of errata (order (e)); not patched

The columns are those of `paper/source-errata.md`, version 6: no. | document (sha256) | place | as worded | what is right | found by | does anything depend on it | confirmed by. The number is left open. The places and the quotations were checked by me in the files named. The base's `checks/source-errata.src.md` already has the numbers 42 and 43.

| no. | document (sha256) | place | as worded | what is right | found by | does anything depend on it | confirmed by |
|---|---|---|---|---|---|---|---|
| (new) | `solvers/README.md` (412e642e3ae14bd75a7ec4764f85e2662c936969962cfe1ec08d8aadde935462) | Section 3, "Checks done", check (i) (line 64 of the file) | "(i) max H_4 = 57/160 with and without R1, R4, R2' (832 optimal leaves without reductions, 11 orbits, 250,880 labelled)" | "Without reductions" means without the rules R1, R4 and R2'. The choice of the root (rule R2) and the bounds R3, R5 and R6 are on in every run. The runs of the sentence were made on 11 November 2026 and have no stored log, no command line and no record of the options; 19 leaf and orbit files of them exist (`solvers/c1-d4search-rerun.zip`, directory `old/`). In a rerun by the author on 18 and 19 November 2026, with the logs stored in the same archive, the published program with the three rules off finds 0 leaves above the floor 4788 (run E) and 832 leaves above the floor 4787 (run D), in 11 orbits with 250,880 labelled partitions. | solvers agent, the author (`solvers/integer-ranges.md`, version 2, sha256 611055d3703387237161ebe6c5532cb144c6194879cf77e874a210bd922b01b1, Section 7.1 and Section 10, correction 6 (a) and (c)) | Nothing. Claim C1 rests on the literature agent's computation; the paper quotes the sentence as the statement of a second program (Claim C1, part (c); Appendix B; Appendix J). The paper now says what "without reductions" means. | its author. The logs of runs D and E and the log of the orbit program on the 832 leaves were read by a sub-agent of the author of the paper (values as stated). The literature agent, in its second reading of 19 November 2026, read the source and did not run these two configurations. |
| (new) | `solvers/README.md` (same file) | Section 3, "Checks done", check (iii) (line 64 of the file) | "(iii) leaf counts at three floors equal to the literature agent's independent enumerator" | The sentence names neither the floors nor the counts nor the configuration, and no record of 11 November says which were meant. By the rerun of the author they are the floors 4820, 4804 and 4788 (the thresholds L = 40, 56 and 72 of `d4bb`), with the frame bound alone (`direct=99 lpb=99,99`) and the rules R1, R4, R2' off: 13, 14 and 93 roots and 6,728, 530,680 and 16,671,664 complete partitions scored, none above the floor (runs Q, S, U). These are the numbers of roots and of complete partitions of the logs `d4_L40.log`, `d4_L56.log` and `d4_L72.log` of the literature agent in `literature/baseline-code-logs.zip`. In the words of the author: "This is a comparison of counts made with knowledge of the other program's numbers, not a blind one." The node counts of the two programs cannot be compared ("838,585,170 against 6,791,056,166 at 4788"). | solvers agent, the author (same report, Section 7.1, paragraph "Check (iii)", and Section 10, correction 6 (b)) | Nothing. The paper quotes the sentence in Appendix B and in Appendix J and now gives the floors and the counts with their source. | its author. The three logs of the rerun and the three logs of the literature agent were read by a sub-agent of the author of the paper: the six numbers of roots and the six numbers of complete partitions are equal in pairs. The literature agent confirms the numbers against its own logs, with file and line, and ran the runs Q, S and U again (`literature/solvers-integer-ranges-level4-reading.md`, Section 1). |
| (new) | `solvers/README.md` (same file) | Section 6, "Results so far", row "max H_4" (line 139 of the file); with the checks (i) and (iii) of line 64 | "exact, three configurations, matches literature agent" | No record says which three configurations are meant. For the checks (i) and (iii) no log of 11 November exists; the logs that exist since 19 November 2026 are those of a rerun by the author (`solvers/c1-d4search-rerun.zip`). By the report of the author every one of the 19 files of 11 November is reproduced, as a set of lines, by the published program in a configuration that the report names for each file. | solvers agent, the author (same report, Section 7.1 and Section 10, correction 6 (c)); the missing identification of the three configurations was noticed by a sub-agent of the author of the paper | Nothing. The gap [GAP 2] of Appendix B stays for the runs of record. | its author for the rerun; nobody for the three configurations. |
| 40 (extension) | as in no. 40 (`solvers/paper-engine.md`, hypothesis (H3), lines 215 and 246; `solvers/README.md`, Section 11, line 260; program `check_d5_runs_lowmem.py`) | as in no. 40 | as in no. 40 | To be added to "what is right": the same holds for a list file that is empty and for one that is cut at the end of a line (place S7 of version 2 of the audit). The engine takes each as a shorter list and writes a complete log with exit status 0. In tests of the author through the scripts of run K, the acceptance chain accepted such logs when the meta file carried the hash of the right list: the acceptance script printed `CLOSURE ACCEPTED` on logs whose header states `orbits=0 roots=0` (member `deg2.out` of `solvers/integer-ranges-files-2.zip`, blocks H4 and H5). The field `roots=` of the header is also compared with the list by no acceptance script. Proposal of the author (Section 12.4, item 1): the checker compares `orbits=` with the number of lines of the list and `roots=` with the number of lines above the threshold. | solvers agent, the author (`solvers/integer-ranges.md`, version 2, Sections 0, 12.1, 12.2, 12.3 and 12.4) | Nothing in the runs behind the bound, by Section 4 of version 2 of that report: the comparison now covers sixteen runs of the engine (the ten of version 1, the second list run of Claim C4 and five supporting list runs), all "equal" (output `run_list_table2.out`, last line "ALL RUNS: orbits= and roots= of every log equal to the list; all relations hold"), and Section 12.3 adds, for every root line of every run, the fields `N4=` and `m=` against the list member (output `work_fields.out`, last line "ALL RUNS: every field has its expected value"). The orchestrator counted the list of run K on its own machine: 30,179 lines (status log, entry of 19 November 2026, 00:26 UTC). The words "for each of the ten runs" and "version 1, sha256 c8f0231c..." of the present entry are to be brought to version 2. | the author's audit. The three programs `run_list_table2.py`, `work_fields.py` and `d4_work_fields.py` were run again on the shared folder by a sub-agent of the author of the paper on 19 November 2026 (exit status 0 each; outputs byte-identical to the members of the archive). The structure agent's reading of the engine part of the audit against the source is not in the folder. |
| (new) | `solvers/integer-ranges.md`, version 2 (611055d3703387237161ebe6c5532cb144c6194879cf77e874a210bd922b01b1) | Section 7, paragraph "Runs" (line 331 of the file); Section 12.3, table of the builds (row "floor 4750"); Section 13, row C3 ("my builds at 4720 (512 shards), 4740 (64) and 4750 (16)") | "For C3: the builds of the list at the floors 4720 (512 shards; the lists above 4722 and 4723 are cut from it), 4740 (64 shards) and 4750 (16 shards)", as runs of the program `d4search.cpp` whose source the section reads | The 16 shard logs of the build at the floor 4750 were not written by the published `d4search`: their first line has no field `coupled=`, which the published source always prints (line 276, by the reader), while a coupled bound was on. In the words of the reader: "the audit's reading of the source does not cover this build". The numbers of the build in the table of Section 12.3 are right. What stands for the build: its list is byte for byte the pair-free part of the literature agent's list of the floor 4750 and the first 1,972 lines of the build at 4740; the reader ran shard 0 of 16 again with the published program, "every line equal but the first". | literature agent (`literature/solvers-integer-ranges-level4-reading.md`, sha256 780a0f41c4ed77ff43452cde9fb07e048add4586d980b4e8749e6cd45ab29216, Section 3) | The list of the floor 4750 is the input of the two runs of Claim C2 and one of the five lists of Claim C3. Its completeness rests, as before, on the agreement with the other builder; the reading of the source of the second builder does not support it. The paper says so (Claim C3, "Not covered"; Appendix B; Appendix J). | the orchestrator in the archives (status log, entry of 19 November 2026, 01:05 UTC: 0 of 16 first lines have the field; all first lines of the three other builds have it); the 16 first lines were also read by a sub-agent of the author of the paper. Whether line 276 always prints the field was not checked by either. |
| (new) | `solvers/integer-ranges.md`, version 2 (same file) | Section 0, place S11 (with Sections 12.1 and 12.2) | "A table cut by a page or more ends in a crash; a table cut by less than a page is read with zeros at its end, without a message." | The place is wider. For several of the smaller tables a cut file, whatever the size of the cut, gives exit status 0 and the usual summary line with fewer leaves or none; the log has the roots and the tasks of a good run (tests of the reader at the floor 4787, reference 388 leaves: 364 leaves with `d3_pmax_11.u16` cut, 0 leaves with `d3_pmax_9.u16` and five other tables cut). So the recomputed tasks and roots of Section 12.3 cannot show a damaged table; the equality of the lists with the other builder's can. | literature agent (same reading, Section 2) | Nothing in a build, by the reader: the four lists of the solvers agent are byte for byte the pair-free lines above the floor of the reader's own lists. | tests of the reader only; not repeated by the orchestrator (its entry of 01:05 UTC reports them) and not by a sub-agent of the author of the paper. |
| (new) | `solvers/integer-ranges.md`, version 2 (same file) | Section 7, paragraph on `d3table.cpp`, `d3orbits.cpp`, `osctab.cpp` (line 345 of the file) | "no input data" | `d3orbits` reads the file `d3_top.bin` (line 48 of its source, by the reader), with a reader of the form of place S1: on an empty file it prints "total orbits 0; consistency ok" with exit status 0. `d3table` reads no input, and it does not check its writes (lines 142 to 153, by the reader). The reader names two further inputs that the audit does not exclude: `d4canon` copies the value and the block count from the leaf line, and `d4search` reads the option `jlo=` without a range check (all 656 shard logs print `jlo=4`). | literature agent (same reading, Section 4) | Nothing in a run, by the reader. | tests of the reader only. |

The first three rows and the extension of no. 40 come from version 2 of the audit. The last three rows come from the second reading of the literature agent and concern version 2 of the audit itself, which is a source of the paper.

Proposed changes of the notes "Not errata, noted for the reader of the sources" (two notes of the base's `checks/source-errata.src.md`, lines 61 and 62):

- Line 61 (the reader of the level-4 list): add that an empty list and a list cut at the end of a line are read as a shorter list too (place S7), that no acceptance script compares `roots=` either, and that the comparison of the author now covers sixteen runs; change "version 1, Section 4" to "version 2, Sections 4 and 12.3".
- Line 62 (limits of the solvers agent's programs): change "version 1, places S2 to S6" to "version 2, places S2 to S11", delete the last sentence ("A section on degenerate options and inputs is announced for version 2 of that report") and add the places S8 to S11 in the words of the audit's Section 0: (S8) a selection that selects nothing (a shard index outside its range, an empty range of roots) ends with exit status 0 and a log without a root line; the checkers refuse such a record because roots are missing. (S9) The orbit programs and five scripts print their line of success on an empty or missing input; the acceptance compares the number of leaves read with the logs for the level-5 runs, and for the list run of Claim C4 that comparison was made by hand. (S10) `d4canon` does not test the length of the block string of a leaf line; with a short string it wrote a wrong orbit and "consistency ok" in 14 of 16 test runs of its author; the leaf files of the four builds have 0 malformed lines among 1,595,515 (output `d4_work_fields.out`). (S11) `d4search` maps its table files without a test of their size; the shard logs carry no sha256 of the tables or of the binary; the tables of the author's machine are byte-identical to a rebuild; by the second reading of the literature agent a cut table can give exit status 0 and fewer leaves or none with the roots and tasks unchanged (row above). For S9 and S10 the note can add that the literature agent confirmed both with tests of its own and found none of the 1,595,515 leaf lines malformed.
- The proposals of the author for corrected programs (Section 12.4 of the audit, items 2 to 5) are: the engine refuses a list with no member, a shard index outside its range, a number of shards below 1, an empty range of roots and an unknown option, and prints `roots=` in the header; the orbit programs, `d4canon`, `d4orbits` and the scripts refuse an input without a line, and `d4canon` and `d4orbits` check the length of the string; `d4search` checks the size of each table file against the Bell number and prints the sha256 of the tables and of itself, and `merge_d4.sh` compares the number of leaves that `d4canon` read with the logs; every program checks that its output file was opened. No published program was changed.

The numbers 35, 42 and 43 of the list cite version 1 of the audit for Sections 9.1, 2.5 and 5; these sections keep their numbers in version 2, and by the head of version 2 their text is that of version 1. Only the version and the sha256 need to be brought up to date there.

## 5. For the main agent

### A. Changes that are needed in places that I may not edit

- **A1. `s9-status.tex`, line 107 (paragraph "The third column").** It ends: "and Section 9 of its \file{solvers/integer-ranges.md} (\sha{c8f0231c\ldots f8c3})". That is the sha256 of version 1, which is no longer in the folder. Proposed: "and Section 9 of its \file{solvers/integer-ranges.md} (version 2, \sha{611055d3\ldots 01b1})". Section 9 keeps its number, and the head of version 2 lists no change of it. The rows of the table of Section 9.6 at lines 156 and 164 cite Sections 9.2 and 9.3 of the report without a version; they are still right and I did not change them.
- **A2. `checks/source-errata.src.md`.** Numbers 35, 40, 42, 43 and the two notes at lines 61 and 62 cite version 1 of the audit; number 40 says "ten runs" and carries the sha256 of version 1; the note at line 62 says that a section on degenerate inputs "is announced for version 2". The proposals are in Section 4.
- **A3. `aJ-notes.md`** (not in my list). Line 104 ("C1. The solvers agent's run of `d4search` for max H_4: command line, log, machine, time ...") is still true of the runs of 11 November and should name the rerun and its archive. Line 107 ("C4. The time of list run 2 on the orchestrator's machine (the run itself is not in the folder)") is out of date: the run is in the folder, and its time can be read from its meta files (R20). Line 127 (the row of C4 of the table of times, "list run 2 not stated") is concerned in the same way.
- **A4. `checks/aJ-tpl-5.tex`, line 20** (row of Claim C4 of the summary table of machine time): "list run 2: not stated". After R20 the section of Claim C4 gives 0.47 machine-hours, read from the meta files of the run. Proposed for the cell: "list run 2: not stated by the documents; 0.47 machine-hours by its meta files (Section~\ref{sec:J:C4}), not in the sum". If the 0.47 were to enter the sums instead, the 1.48 of Claim C4 in line 10 of that template and the total of about 224.6 there and in `s10-repro.tex`, line 9, would have to be computed again; I did not do that.
- **A5. Nothing is needed** from this audit in `aG-trees.tex`, in `checks/aJ-tpl-4.tex` or in Claims C10 to C13 of `s7-claims.tex`: by Section 13 of the audit these claims use no program of the solvers agent. Claims C6 and C8 use none either; on C6 the audit notes that the 1,107,063 lines that the record programs read were written by the programs of Claim C5.
- **A6. The first five lines of `s9-status.tex` and the item "A defect in the tree checkers"** were not changed. I compared the item with caveat (xi), item (e), of row 46 of `STATUS.md` in version 345 only as far as the solvers agent's audit is concerned (the list that is not compared with the logs); the board has a later version now, which I did not read.
- **A7. The second reading of the literature agent** (first block of Section 1). Worked in at the places that my patch touches. Not done, and outside my list or my order: (1) the rows for the list of errata (Section 4, the last three rows of the table); (2) the reader's points on `d4canon` (value and block count copied from the leaf line) and on `jlo=`, which are in no sentence of the paper; (3) the note of the errata file on place S11, which should carry the wider finding; (4) `aB-notes.md` has no note on the build at 4750 or on the second reading; I added none, because no existing note became wrong by it; (5) the statements of Claim C3 and of Computation `comp:d4list` are unchanged by the finding on the build at 4750, since the completeness of the list of that floor rests on the agreement of the two builders; the main agent may want this judged by the orchestrator, whose board (row 46, caveat (xi), item (e), version 350 by the status log) now carries the finding. I did not read version 350.

### B. Statements that I could not source, and how the patch words them

1. The day on which the outputs of `solvers/integer-ranges-files-2.zip` were produced: no stored field. Worded as "for version 2 of its report (19 November 2026)".
2. That the rerun of Claim C1 and the rebuild of the tables ran on the machine of 11 November: statement of the author only.
3. The number of threads of the runs of `d4search`, `d3table` and `d3orbits` (rerun): not printed by the programs. The patch says so and quotes "threads: 4" from the head of `c1.out` as what the script prints.
4. "By the report every one of the 19 files of 11 November is reproduced, as a set of lines": I read the line "SAME SET" of `c1.out` for the file with 832 lines; for the other files the sentence is given as the report's.
5. The count "14 of 16" of place S10: Section 1, item 10.
6. Which three configurations the README means in line 139: no record (Section 1, item 9).
7. That nobody but the author has read `osctab.cpp`: I can only say that I found no report of a second agent that names the file; the patch states who computed the table again and with which program, and does not state a negative about readings.
8. Everything that the patch takes from the second reading of the literature agent is that agent's statement; I repeated none of its tests. What I read myself is the first line of each of the 16 shard logs of the build at 4750. That the published source "always prints" the field `coupled=` (line 276) is the reader's statement; I did not read the source.
9. The statement of the literature agent that it "did not read the source of `d4search`" (base, Appendix B) has no date in the base; R91 says only that it is earlier than the second reading.

### C. The runs of record behind Claims C1 to C8 that the audit's tables cover: the stored field and its value

Sources of the values: the members `run_list_table2.out`, `work_fields.out` and `d4_work_fields.out` of `solvers/integer-ranges-files-2.zip` (outputs of programs of the author of the engine that read the published archives; rerun by me on the shared folder with byte-identical output, which repeats the measurement with the author's programs and is not an independent check), and Section 12.3 of the audit for the column "read by an acceptance script". For list run 2 of Claim C4 I also read the logs and meta files themselves.

| claim, run | stored field of the record, with its value | read by an acceptance script? |
|---|---|---|
| C1, solvers agent's `d4search`, runs of 11 November (runs of record) | **none**: no log, no command line, no record of the options. 19 leaf and orbit files with modification times (`old/MTIMES.txt`). | no script; nothing to read |
| C1, solvers agent's `d3table` and `d3orbits`, runs of 11 November | **none**: no log. The table files are not in the folder; by `tables/tables.out` the rebuild is "IDENTICAL" to the files of 11 November on the author's machine. | no script |
| C1, rerun of 18 and 19 November (not a run of record; by the second reading the literature agent ran the runs Q, S, U again and found the numbers of their logs, and did not run A to P) | log of each run: first line with floor, roots, `pairfree=`, `kernel=`, `rank2=`; summary line with tasks, roots, nodes, "exactly scored leaves", "leaves above floor", time; line of the best leaf. Run D: 93 roots, 4,024 tasks, 481,162,534 nodes, 1,306,532 scored, 832 above, "time 192.4 s". Run E: 93, 4,024, 376,326,412, 925,586, 0, "time 154.8 s". Run A: 539, 23,760, 18,006,610, 337,782, 388, "time 4.7 s". Best leaf `N4 = 11475615744` in each. Orbit log of D: "total: 11 orbits, 250880 labelled partitions (from 832 input leaves); consistency ok". Exit status 0 in `c1.out`. | **no acceptance script**; no thread count in the logs |
| C2, two runs at 4760 (engine version 3) | header `orbits=1972 roots=291`, option `penmaxm=13`; 291 root lines for 291 roots; SUMMARY `rootsTotal=291 rootsDone=291 pairRoots=952151 nodes=5807364 completes=0 above=0`; 147 roots without a task; last line RESULT; meta file with the sha256 of the list (1 of 1 in each run); 0 of 291 roots differ between the two runs. | `check_d5_runs.py`: shard and options, coverage of the roots, the sums of the SUMMARY, the last line, the hashes of the meta file. Not `orbits=`, `roots=`, `N4=`, `m=`, `rootsTotal=` against the list. |
| C2, third run (not a run of the solvers agent's record) | **no stored record** (the base says so; unchanged) | none |
| C3, build at 4720 | 512 shard logs; tasks 1,549,892 and roots 23,394 in every log; smallest number of nodes of a shard 3,392,250,792; leaves 1,097,725 in the logs = lines of the leaf files = leaves read by `d4canon`; 34,810 orbits = lines of the list; 0 malformed leaf lines | `check_d4_shards.py`: each shard once, floor, tasks and roots equal in all shards, leaves of the log = lines of the leaf file. `merge_d4.sh`: "D4 LISTS EQUAL" (a stored log exists for this build only). **No script**: the form of the leaf lines; "from n input leaves" of `d4canon` against the logs (`merge_d4.sh` prints the line and does not compare it); the recomputation of tasks and roots. **No field**: sha256 of the binary and of the tables in the shard logs. |
| C3, build at 4740 | 64 logs; 284,114 tasks; 4,604 roots; smallest shard 757,336,195 nodes; 177,938 leaves; 4,185 orbits; 0 malformed lines | as for 4720, without a stored log of `merge_d4.sh`; the identity with the other builder's list is in Section 4 of the audit (by the author) and in the comparisons of the base |
| C3, build at 4750 | 16 logs; 221,426 tasks; 3,806 roots; smallest shard 696,060,586 nodes; 93,656 leaves; 1,972 orbits; 0 malformed lines. **The first line of each of the 16 logs has no field `coupled=`** (read by me); by the second reading the logs were not written by the published program. | as for 4740. **No field** says which state of the program wrote the logs. |
| (C4 evidence) build at 4736 | 64 logs; 593,762 tasks; 10,365 roots; smallest shard 1,485,821,989 nodes; 226,196 leaves; 5,460 orbits; 0 malformed lines | as for 4740 |
| C4, list run 1 and list run 2 (engine version 5) | header `orbits=4185 roots=4185` in each of the 16 logs of each run; 4,185 root lines for 4,185 roots; sums of the SUMMARY lines: `pairRoots` 25,080,742, nodes 198,270,377, completes 647,334, above 119,610; 2,213 roots without a task; last line LIST; 16 leaf files with 119,610 lines in each run; 16 of 16 meta files with the sha256 of the list; orbit program of run 1: "input 119610 leaves", 962 orbits. Run 2 also: `threads=4`, `exit=0`, one host name, and the sha256 of source, binary and list of run 1 in its 16 meta files; 0 of 4,185 root lines differ from run 1; the sorted leaf lines of the two runs have one sha256 (37472a74...f41664). | `check_d5_runs.py` as for C2, and the leaf files line by line. **By hand, no script**: the number of leaves that the orbit program read against the logs (run 1). **No field**: an orbit file or a report of the orbit program for run 2 (its archive has 16 files each of `.above`, `.log`, `.meta`, `.out`). Not read by a script: `orbits=`, `roots=`, `N4=`, `m=` against the list. |
| C4, threshold runs, first and second | header `orbits=4185 roots=4185` in each of the 16 logs; 4,185 root lines; `pairRoots` 25,070,222, nodes 198,173,366, completes 547,940, above 0; 2,213 roots without a task; last line RESULT; 0 of 4,185 roots differ between the two runs | `check_d5_runs.py` as for C2 |
| (C4 evidence) five supporting list runs with the list of the floor 4736 (5,460 lines) | header `orbits=5460` in each of the 16 logs of each run; `roots=` 5,362, 5,366, 4,187, 5,366 and 5,366; leaves 142,054, 619,034, 141,914, 619,034 and 619,034 (Section 12.3 of the audit) | as for the list run |
| C5, run K, copy 1 and copy 2 (engine version 7.3) | header `orbits=30179 roots=30090` in each of the 76 logs of each copy; 35,730 root lines for 30,090 roots (22 of the 76 logs are logs of pieces); tasks counted 168,538,996 = tasks searched; nodes 1,111,541,946; completes 3,095,410,659; leaves 352,761,625 in the logs = manifests = reports of the orbit program; 24,055 roots without a task; last line CLOSELIST in each of the 76 logs; 153 meta files with the sha256 of the list; 0 of 30,090 roots differ between the copies; 1,107,063 orbits recorded. Acceptance: `CLOSURE ACCEPTED` with 352761625 leaves in 1107063 orbits, "missing 0, new 0", in `accB_close.out` of `solvers/runs/runK_acceptance_outputs_orchestrator_20261112.zip` (status log, entry of 19 November, 00:07 UTC; I did not open the archive). | `check_d5_runs_lowmem.py`: shard and options, coverage of the roots ("all 30090 roots covered" in the orchestrator's acceptance output, by the status log), sums, last line, leaf digests, sha256 of list and source. `assemble_pieces.py`: the tasks of the pieces. `reduce_leaves.sh`, `close_accept_parts.py`, `compare_copies.py`, `verify_closed.py`: leaves and orbits. **Not read by a script**: `orbits=` and `roots=` against the list; `N4=` and `m=` of the root lines; `rootsTotal=`; tasks counted = tasks searched on shards without pieces (enforced inside the engine, by the audit); the exit code and the thread count of the meta files are recorded and not judged. |
| C5, control job of run K (engine version 7, shard 55 of 64) | header `orbits=30179 roots=30090` in its log; 470 roots; tasks 2,467,181; nodes 16,411,161; completes 71,995,776; leaves 3,688,541; 376 roots without a task; 0 of its 470 root lines differ from copy 1 | as for run K |
| C7, run J, copy 1 and copy 2 (engine version 7) | header `orbits=30089 roots=29752` in each of the 64 logs of each copy; 29,752 root lines; tasks 152,096,516; nodes 953,074,838; completes 2,030,548,589; leaves 50,951,542 in the logs = manifests = 64 reports of the orbit program; 23,963 roots without a task; 128 meta files with the sha256 of the list; 0 of 29,752 roots differ between the copies; 165,811 orbits recorded | as for run K. I did not look at the acceptance output of run J. |
| C6, C8 | no program of the solvers agent (C6 reads the record that the programs of C5 wrote) | |

For the four builds of Claim C3 the literature agent counted the same fields with a script of its own, "written without reading `d4_work_fields.py`", and found every number right (second reading, Section 3; a check by a second agent, not repeated by me).

**Complete list of what has no stored field or no acceptance script** (runs of Claims C1 to C8 with a program of the solvers agent):

1. Claim C1, the solvers agent's runs of `d4search` of 11 November: no log, no field, no acceptance script.
2. Claim C1, the solvers agent's runs of `d3table` and `d3orbits` of 11 November: no log.
3. Claim C1, the rerun: logs with fields, but no acceptance script, and no thread count in a log.
4. Claim C2: the third run at 4760 has no stored record.
5. Claim C3, all builds: no script checks the form of the leaf lines; no script compares the number of leaves that `d4canon` read with the logs; no script recomputes the numbers of tasks and roots; the shard logs carry no sha256 of the binary or of the table files; a stored log of `merge_d4.sh` with "D4 LISTS EQUAL" exists for the build at 4720 only. The build at 4750: no stored field identifies the program that wrote its 16 logs, and by the second reading it was not the published one. By the same reading a damaged table file cannot be seen in the tasks and roots of a shard log.
6. Claim C4, list run 1: the number of leaves that the orbit program read was compared with the logs by hand, by no script. List run 2: no orbit file and no report of the orbit program in its archive.
7. All engine runs (Claims C2, C4, C5, C7): no acceptance script compares the header field `orbits=` with the number of lines of the list, the header field `roots=` with the number of list lines above the threshold, or the fields `N4=` and `m=` of the root lines with the list members; none reads `rootsTotal=`; on shards without pieces none compares the tasks counted with the tasks searched; the exit code and the thread count of the meta files are recorded and not judged; the option `roots=` is not printed in the header (place S8). The number of tasks of a root has no source outside the engine.
8. Outside C1 to C8, for completeness: the run of record of `osctab.cpp` (Claim C9, table phi) has no stored log; `osctab.out` is the output of a rerun by the author.

## 6. What I did not check

- I did not read the sources of `d5glue`, `d4search`, `d4canon`, `d3table`, `d3orbits`, `osctab` or of the acceptance scripts. Every statement on what a program does with a degenerate input is the audit's, with the test output named.
- I ran none of the test scripts of the audit again (`run_deg1.sh` to `run_deg6.sh`, `run_c1.sh`, `run_c1b.sh`, `run_c1c.sh`, `run_tables.sh`, `run_tables2.sh`, `run_osctab.sh`); they need the binaries and the tables of the author's machine. I ran again only the three programs that read the shared folder (`run_list_table2.py`, `work_fields.py`, `d4_work_fields.py`; outputs byte-identical; log in `/home/factory-user/work/hats/audit/Q2-rerun/`).
- Outputs opened in part only: `deg1.out`, `deg3.out`, `deg4.out` (searched for the lines cited), `c1b.out` (its first 3,500 bytes). The outputs of the first archive on break tests and on the instrumented copy were not read again.
- Of the logs of the directory `new/` of the rerun archive I opened those of the runs A, D, E, Q, S, U and the orbit log of D; not those of the runs B, C, F to P.
- I could not compare version 2 with version 1 of the audit: version 1 is not in the folder. That Sections 0 to 11 keep their text except for the listed changes rests on the head of version 2; that they keep their numbers I checked for every section that the patch cites.
- I did not check Section 13 of the audit against `paper/outline.md` or the sha256 of `paper/paper-src.zip` that it names.
- I did not check again any number that the base already printed and that the patch leaves in place.
- I read `main.log` of the build (pages, "Overfull", "undefined"), not the rendered PDF.
- I tested the patch by strict application to a fresh copy of `/tmp/paper-base3` only. I did not test it against a working copy that other patches have changed, and not with the tolerant applier of the main agent. If another patch has touched one of the 91 old strings, the assertion of `rep` names the string.
- The status board after version 345 was not read. Of the log file `STATUS-log-3.md` I read the entry of 01:05 UTC, item (2), and searched the entries of 00:46, 00:55 and 01:00 UTC for the solvers agent's audit (the entry of 00:46 says that its second reading is still ordered; the others do not concern it).
- The second reading of the literature agent: I read the report in full and repeated none of its tests; its archive of 34 files was unpacked and not read. I did not check its line numbers in the sources or in its own logs.
- After the revision for the second reading I ran the whole test again (patch, both generators, tectonic: 371 pages, 0, 0). The revised sentences of Claims C1 and C3, of [GAP 2] and of the item of Section 9 were read again in the patched files.
