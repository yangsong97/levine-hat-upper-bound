# patch-P3: the literature agent's programs behind Claims C1 to C4, brought up to `literature/integer-ranges.md`

Helper P3, 18 November 2026. Base: `/tmp/paper-base`. Nothing was published and the author's working copy was not touched.

Report used: `S/literature/integer-ranges.md` (49,260 bytes, sha256 `7357852e375ab2ee7bc1d2a46bfa57022a6c0d6ae9013aed91b09f287a6829b1`; both values checked), read completely, with its archive `S/literature/integer-ranges-tests.zip` (44,413 bytes, sha256 `7a6ea9cdcb929ef86fe833dd2278500d9397550ebe260b3c3a57a1eb9c21d9b6`), of which I read `README.txt`, `runs_table.log`, `rootcheck3_317.log`, `leafcheck_inttest.log`, `bt_threads.log` and parts of `bt_degen1.log`. The report is the audit of the programs by their author (the literature agent; `bb5V.cpp` is the outside repository's program, which the literature agent audited and ran again). Every new sentence says so ("by the audit of the program by its author", "by tests of the same audit"). It is nowhere called a check by a second agent.

## 0. Files, how to apply, result of the test

| file | what |
|---|---|
| `/home/factory-user/work/hats/audit/patch-P3.py` | main patch: `aB-inputs.tex` (24 `rep` calls, B01 to B24) and `checks/aJ-tpl-1.tex` (13 `rep` calls, J01 to J13); 37 in all |
| `/home/factory-user/work/hats/audit/patch-P3-s7.py` | `s7-claims.tex` only (9 `rep` calls, S01 to S09), to be merged by hand if another helper changed the same sentence |
| `/home/factory-user/work/hats/audit/patch-P3-changes.md` | this list |

Apply: `python3 patch-P3.py <copy>`, `python3 patch-P3-s7.py <copy>`, then `python3 checks/gen_aJ.py` and `python3 checks/gen_aJ_docs.py` in the copy, then build.

Test on a fresh copy of `/tmp/paper-base` (`/tmp/paper-P3-test`), both patches applied: no assertion failed; Appendix J regenerated; `tectonic --keep-logs main.tex`: **301 pages** (the base builds to 295), **0 "Overfull", 0 "undefined"**, 0 "Missing character". `standalone-B.tex` alone: 31 pages, 0 "Overfull".

Two things about the test that the author must know:

1. **`checks/gen_aJ.py` stops on the base** with "a report that the text calls absent is now in the folder: ['designs/treecheck2p-W-range.md']". As instructed I did not touch its list `rep`. In my test copies only, I commented out the one line `if there: raise SystemExit(...)` (line 288). The patch does not contain this change.
2. **Size of the generated file.** `aJ-computations.tex` regenerated from the unpatched base has 197,859 bytes; with patch-P3 it has 208,621 bytes. `CONVENTIONS.md` asks for files below 200 KB. The base leaves 2 KB of room, so any addition to Appendix J crosses the line. The additions of this patch to `checks/aJ-tpl-1.tex` are four paragraphs "Fields of the stored logs" and 16 table rows (the template grows from 24,839 to 34,306 bytes; `aB-inputs.tex` from 126,248 to 144,789 bytes, `s7-claims.tex` from 34,926 to 37,915 bytes).

Not in the patch, for the author: `literature/integer-ranges.md` is not in `checks/paper_sources.txt`, so the table of Section J "internal documents" has no row for it. The file is not mine to change. The rows for the report and its archive are added to the table of files of Appendix B (B24) and to Table J.C1 (J04).

What I did not change: any statement, proof or definition; Section 9.6; any file other than the three named. Sentences about the solvers agent's programs are listed in Section 3 and are not in the patches.

## 1. Every change of the main patch

"Base line" is the line of the old text in `/tmp/paper-base`. "ADDED AFTER" means: the old text stays and the text shown is appended. "INSERTED BEFORE" means: the old text stays and the text shown is put in front of it. Otherwise old and new are both given in full.
### B01. `aB-inputs.tex`, base line 110

Place: B.2 evidence, item "The literature agent's table". Source: report 2.1, 2.2.

OLD (stays):

```latex
These are the numbers of (c) for 81920.
```

ADDED AFTER:

```latex
By the audit of these two programs by their author (18 November 2026; read from the code), \texttt{d3table} is exact for every input and an overflow cannot occur: a cover count is a field of 3 bits and never exceeds 7, because every point is covered by exactly 7 of the 14 labels, which the program tests at its start, and a score is at most $7\cdot2^{14}=114{,}688$, in 32 bits. Floating point occurs in printed decimals only. The verdict of the same audit on \texttt{d3orbits} is ``exact''; that program tests its rank function, the order $2{,}688$ of the group and the invariance of the score.
```

### B02. `aB-inputs.tex`, base line 115

Place: B.2 "Not covered". Source: report 5.1, 3.2 (F9).

OLD (stays):

```latex
the count of 93 orbits for 81920 is from this program and from the log of the search of Section~\ref{sec:B:H4}.
```

ADDED AFTER:

```latex
On 18 November 2026 their author computed this file, and the root file of the list builder, again from the definition, with a new program in Python that uses no code of the table, orbit and search programs (\file{rootcheck3.py}). It tests the value of every line, the size of its orbit under the $2{,}688$ maps, that the orbits are disjoint, and the numbers of partitions, for every value and for every bound $L$ tested, against the counts in the whole table ($L=40$, 56, 72 and 104 for the first file; $L=100$, 110, 120, 130, 136 and 140 for the second). All checks passed, for the 585 lines with $1{,}380{,}304$ partitions and for the $3{,}608$ lines with $8{,}499{,}884$ partitions. This is a check by the author of the programs, not by a second agent, and its counts rest on the table $\mathcal T_3$, which was not computed again on that day. By a test of the same audit, \texttt{d3table} started with a thread count of 0 writes a table of unset entries and prints ``done''; the search programs of Sections~\ref{sec:B:H4} and~\ref{sec:B:d4list} stop on such a table. The stored log of the table program, \file{logs/d3table.log}, shows ``threads: 4'' and ``unset entries: 0'' (looked up by us), and the table of the runs is the file that Verifier 2's program gives byte for byte.
```

### B03. `aB-inputs.tex`, base line 119

Place: B.2 provenance. Source: report 2.1, 2.2, 3, 5.1, 7.

OLD (stays):

```latex
\file{structure/verification-solvers.md}, Section 3 (``What I did not check'').
```

ADDED AFTER:

```latex
The audit of 18 November 2026 by the author of the programs: \file{literature/integer-ranges.md} (sha256 \sha{7357852e\ldots29b1}), Sections 2.1, 2.2, 3 (finding F9) and 5.1, with its scripts and logs in \file{literature/integer-ranges-tests.zip} (sha256 \sha{7a6ea9cd\ldots d9b6}; \file{rootcheck3.py} and its two logs).
```

### B04. `aB-inputs.tex`, base line 160

Place: B.3 "What was computed": the fields of the stored log of the run of the claim. Source: report 4.1.

OLD:

```latex
ended with 93 roots, $6{,}791{,}056{,}166$ nodes and $16{,}671{,}664$ leaves; the largest
```

NEW:

```latex
ended with 93 roots, $6{,}791{,}056{,}166$ nodes and $16{,}671{,}664$ leaves (the fields ``roots used'', ``nodes'' and ``leaves'' of the stored log \file{logs/d4_L72.log}, which also shows ``threads 4'' and $19{,}953$ tasks); the largest
```

### B05. `aB-inputs.tex`, base line 171

Place: B.3 evidence, item "The program and its runs": fields of the four logs, no acceptance script, integer ranges. Source: report 4.1, 2.3.

OLD (stays):

```latex
with the same set of 242 different values.
```

ADDED AFTER:

```latex
Each of the four stored logs shows ``threads 4''. Their numbers of roots (13, 14, 93, 93) and of partitions of level 3 in the table and in the root file ($20{,}048$, $21{,}392$, $181{,}104$, $181{,}104$) are the numbers that the new computation of the root file by the author of the programs expects (Section~\ref{sec:B:d3}); the runs had $2{,}699$, $3{,}285$, $19{,}953$ and $7{,}840$ tasks. No acceptance script reads these logs: their author read the fields, on 18 November 2026, and for the numbers of tasks, nodes and leaves the only values to compare with are those of the record of the repository. By the audit of the program by its author (read from the code, with the largest values of the logs), \texttt{d4bb} is exact for every $L$ from 0 to 4860 and every root file whose lines are right: a cover count is a field of 4 bits and is at most 15, and the program stops unless the 30 cover words add up to $2^{64}-1$; $\Nt\le15\cdot2^{30}<2^{34}$, and both sides of the final comparison are below $2^{43}$, in 64 bits; the counters of nodes and leaves have 64 bits; floating point occurs in printed decimals only.
```

### B06. `aB-inputs.tex`, base line 180

Place: B.3 "Not covered", item on the root file. Source: report 3.2 (F6), 3.1, 5.1.

OLD (stays):

```latex
The reports of Verifier 2 on a root file are on the file of the list builder with 3{,}608 lines, which is another file.
```

ADDED AFTER:

```latex
The new computation of the file of 18 November 2026 (Section~\ref{sec:B:d3}) is by the author of the programs. It matters for this reason: by a test of the same audit, \texttt{d4bb} uses the value and the orbit size on each line of the root file without a check, and its test of completeness counts with these sizes; a root file with one value lowered was accepted and gave a smaller search.
```

### B07. `aB-inputs.tex`, base line 181

Place: B.3 "Not covered", new item: thread count 0, bad inputs, no acceptance script. Source: report 3.1, 3.2 (F5), 4.1, 6.

OLD (stays):

```latex
\item The run at $L=72$ that gives Computation~\ref{comp:H4} does not use the kernel rule.
```

INSERTED BEFORE:

```latex
\item By tests of the same audit, \texttt{d4bb} started with a thread count of 0 ends with the exit status 0 and its result line, without a search; its log then shows ``threads 0'' and 0 nodes. The stored logs of the four runs show ``threads 4'' and the numbers of nodes given above. In the tests the program refused an empty, shortened or missing root file, a root file with a line removed or repeated or with a changed orbit size, and an empty, short or missing table, and a value of $L$ above 4860 or below 0 was stopped by the test of completeness of the root list. These are single cases; in the words of the audit, ``a program that refuses one bad file may accept another''. The program does not check the thread count, and there is no acceptance script for its logs.
```

### B08. `aB-inputs.tex`, base line 191

Place: B.3 provenance. Source: report 2.3, 3, 4.1, 5.1.

OLD (stays):

```latex
(\file{lvl3.cpp}, \file{chk3_roots72.py} and their logs).
```

ADDED AFTER:

```latex
The audit by the author of the programs: \file{literature/integer-ranges.md}, Sections 2.3, 3 (findings F5 and F6), 4.1 and 5.1; the fields of the four logs are in part B of \file{runs_table.log} in \file{literature/integer-ranges-tests.zip}.
```

### B09. `aB-inputs.tex`, base line 293

Place: B.4 "The first builder": integer ranges of d4list. Source: report 2.4.

OLD (stays):

```latex
is at most the number of the node itself.\reform{6}
```

ADDED AFTER:

```latex
By the audit of the program by its author (18 November 2026; read from the code), the correction is $\lfloor S\cdot2^{13}/2^K\rfloor$ for a sum $S$ over the $2^K$ choices of kept blocks, rounded down, which is the safe direction, and it is computed again only at nodes with $K\le18$, so that $S\cdot2^{13}<2^{33}$; the other quantities are those of \texttt{d4bb} (Section~\ref{sec:B:H4}); the program is exact for every $L$ from 0 to 4860, in both revisions, and floating point occurs in printed decimals only.
```

### B10. `aB-inputs.tex`, base line 396

Place: B.4 "What was computed", first builder: the two node counts. Source: report 4.3.

OLD:

```latex
on 20 machines; $905{,}555{,}957{,}924$ nodes;
```

NEW:

```latex
on 20 machines; $905{,}555{,}957{,}924$ nodes (the node counts of the 40 stored shard logs add up to $905{,}565{,}837{,}443$; each log contains the $253{,}321$ nodes of the generation of the tasks, and the number given here counts them once);
```

### B11. `aB-inputs.tex`, base line 396

Place: B.4 "What was computed", first builder: fields of the 40 shard logs. Source: report 4.3.

OLD (stays):

```latex
in the place of $\omega_4$; it counted 0 violations.
```

ADDED AFTER:

```latex
Each of the 40 shard logs shows ``threads 4'', ``roots used: 3608'' and $8{,}499{,}884$ partitions of level 3 in the table and in the root file, the numbers that the new computation of the root file by the author expects (Section~\ref{sec:B:d3}); the smallest shard has $18{,}782{,}983{,}956$ nodes.
```

### B12. `aB-inputs.tex`, base line 410

Place: B.4 "Evidence", new item before "Repeated runs": what the acceptance scripts read, the single runs. Source: report 4.3.

OLD (stays):

```latex
\item \emph{Repeated runs.} The list of the floor 4740 is also
```

INSERTED BEFORE:

```latex
\item \emph{The stored logs of the first builder, and what its acceptance scripts read} (from the audit of 18 November 2026 by the author of the builder). For the run at the floor 4720 the script \file{check_shards.py} reads from every shard log the thread count, which must be at least 1, the header of the shard, the revision, the line of the written partitions and the 0 violations. It requires the same $L$, floor, roots, tasks and coverage of the root file in all shards, and it compares the written partitions of each shard with the table of values of its log. Its last line is ``RESULT: ALL SHARDS PRESENT AND CONSISTENT''. It does not compare the numbers of roots and tasks with an expected value, and it reads the node counts only to add them up. The script \file{finish.sh} requires 0 inconsistent leaves from \texttt{d4canon2}. The single runs of revision 1 at the floors 4740, 4750 and 4760 have no acceptance script. Their author read the fields of the three logs: ``threads 4'' in each; 720, 589 and 358 roots, as the new computation of the root file expects; $24{,}782{,}550{,}109$, $4{,}808{,}605{,}358$ and $1{,}822{,}556{,}815$ nodes; $207{,}035$, $105{,}557$ and $9{,}160$ partitions written; 0 violations in each. By a test of the same day, the pair-free lines of these three lists are the cuts of the list of the floor 4720, and those of the floors 4750 and 4760 are the second builder's list of the floor 4750 ($1{,}972$ lines) and its cut at 4760 (291 lines). The script of the byte comparison prints the sha256, the lines and the bytes of both files of each comparison; its log has $30{,}179$, $30{,}089$ and $4{,}185$ lines for the cuts 4722, 4723 and 4740.
```

### B13. `aB-inputs.tex`, base line 417

Place: B.4 "What the evidence does not cover", three new items. Source: report 3.1, 3.2 (F5, F6, F10, F11), 2.4, 2.5, 4.3, 6.

OLD (stays):

```latex
\item The sampled comparison at the floor 4730 covers 3.4\% of the written partitions
```

INSERTED BEFORE:

```latex
\item By tests of the audit of 18 November 2026 by the author of the first builder: revision 1 of \texttt{d4list}, started with a thread count of 0, ends with the exit status 0 and a result line, without a search; its log then shows ``threads 0'' and only the nodes of the generation of the tasks. Revision 2 refuses a thread count outside 1 to 256, a shard index outside its range, and an empty or shortened root file. The logs of the runs used here show ``threads 4'' and the node counts given above. Like \texttt{d4bb}, the builder uses the value and the orbit size on a line of the root file without a check; for this file there are the tests of Verifier 2 (Section~\ref{sec:B:d3}) and the new computation by the author.
\item By the same audit, \texttt{d4canon2} is exact on the data that it is given and does not validate the values: it reads the value $\Nt$ of a written partition and does not compute it again, and of the values it tests only that all written partitions of one orbit carry the same one. With an empty input it ends with the exit status 0 and the line \texttt{0 input leaves -> 0 orbits}. Against a wrong or an empty input stand the numbers of lines of the two orbit files of the floor 4720 ($37{,}868$ and $34{,}810$), the comparison of the written partitions with the table of values of each log, the values that Verifier 2 derived again for every line, and the byte comparison with the second builder, which includes the values. The script of that byte comparison prints ``ALL FOUR COMPARISONS BYTE-IDENTICAL'' also for four empty files; its log of 18 November 2026 shows the numbers of lines.
\item No acceptance script compares the numbers of roots, tasks or nodes of a run of the first builder with an expected value, and for the tasks and nodes no expected value exists. The tests of the audit are single cases, and it is an audit by the author of the programs.
```

### B14. `aB-inputs.tex`, base line 426

Place: B.4 provenance. Source: report 2.4, 2.5, 3, 4.3.

OLD (stays):

```latex
\file{literature/d4cuts-bytecmp-20261118.md} (sha256 \sha{28e4946f\ldots95d9});
```

ADDED AFTER:

```latex
the audit by the author of the first builder, \file{literature/integer-ranges.md}, Sections 2.4, 2.5, 3 (findings F5, F6, F10 and F11) and 4.3;
```

### B15. `aB-inputs.tex`, base line 531

Place: B.5 (C): fields of the two logs at 4760; integer ranges of hsearch. Source: report 4.2, 2.7.

OLD (stays):

```latex
Both found nothing, and neither reached a complete partition, so that the result does not depend on the rule for leaves.
```

ADDED AFTER:

```latex
Each of the two stored logs shows 291 ``roots with value $>$ tau'' and, in its header, a member list of $23{,}848{,}160$ members on 9 levels; these are the numbers that the list of level 4 gives. Each has a line for every one of the 291 roots, with all its tasks run and with its number of nodes; 136 roots are closed at the root, and the count ``FOUND'' is 0. By the audit of the engine by its author (18 November 2026; read from the code), every comparison with the threshold is made in integers of 128 bits after clearing denominators, one bound uses products of 256 bits, and no floating point enters a decision. Its verdict is ``exact in the runs, with margin'': the largest number of blocks of a node in all 484 logs of the engine is 19, and an overflow, which would be silent, needs 62 blocks with the parameters of the runs.
```

### B16. `aB-inputs.tex`, base line 541

Place: B.5 evidence for (B), item "Run again": the acceptance script and the fields of the 58 logs. Source: report 4.2.

OLD (stays):

```latex
The surviving partition was evaluated again with the auditor's own program.
```

ADDED AFTER:

```latex
The comparison with the published logs is made by the auditor's script \file{compare_rerun.py}, which reads the nodes, the leaves, the roots, the total of the tasks, the size of the member list, the counters of the self-tests and the settings of the bounds of every range. Run again by its author on 18 November 2026 on the three archives of logs, it printed ``repository chunks: 57; rerun and compared: 57; with differences: 0'', ``rerun nodes 71462105356 (repository total 71462105356)'' and ``RESULT: COMPLETE AND IDENTICAL''. All 58 stored logs (the 57 ranges, one of them twice) show 291 roots, $43{,}500$ tasks in all, $23{,}848{,}160$ partitions in the member list, 0 violations and 0 consistency failures; 291 and $23{,}848{,}160$ are the numbers of the auditor's own list of level 4. The logs do not print the number of threads.
```

### B17. `aB-inputs.tex`, base line 544

Place: B.5 evidence for (B), new item: integer ranges of bb5V and degenerate inputs. Source: report 2.11, 3.1, 3.2 (F13), 4.2.

OLD (stays):

```latex
\item \emph{The limits that the audit states.}
```

INSERTED BEFORE:

```latex
\item \emph{Integer ranges, and empty inputs} (a second document of the auditor, of 18 November 2026; \texttt{bb5V} is not its program). Read from the code: the evaluator of \texttt{bb5V} holds 1000 minus a count in fields of 16 bits; the weighted counts are at most $31\cdot15=465$, so that a field stays between 535 and 1000; sums have 64 bits and the final comparisons 128 bits; the tests by \texttt{assert} are active; floating point occurs in a test mode and in printed values only. Three sizes are not tested by the program: an array of 512 counters indexed by the root (the run has 291 roots), level numbers of 8 bits (9 levels), and a buffer of $2^{14}$ bytes for an option that the run left at its default. The verdict is ``exact in the run'', with these margins. The two programs of the repository that make the tables and the lists were not examined for integer ranges; their outputs had been compared with the auditor's own. Tested: with an empty range of tasks, with an empty or shortened root file, and with an empty envelope file, \texttt{bb5V} ends with the exit status 0 and 0 violations (with the empty envelope file it closes every root at the start and generates no task); with an empty list file it runs on, with another total of tasks ($44{,}440$). For the rerun the fields named above stand against these cases: 291 roots, $43{,}500$ tasks and $23{,}848{,}160$ members in every log, and the numbers of nodes, which the script compares range by range with the repository's logs.
```

### B18. `aB-inputs.tex`, base line 550

Place: B.5 "For (C)": no acceptance script; findings F1 to F4 and what excludes them. Source: report 3.1, 3.2 (F1 to F4), 4.2, 6.

OLD (stays):

```latex
The literature agent states that it knows of ``no check of the later additions''.
```

ADDED AFTER:

```latex
The two logs of the runs at 4760 have no acceptance script; their author read the fields named in (C) on 18 November 2026, and found no line of a root with tasks run and no node. This matters because of four results of tests in the same audit (made with version 8, and for the thread count also with version 6; the versions 2 and 6 were compared with version 8 by reading). Started with a thread count of 0, the engine writes the log of a clean and complete run in which only the node counts are 0, and the log does not print the thread count. It accepts an empty or shortened root file; the log then shows a smaller number of roots. It accepts a member list made from a shortened orbit file, and it trusts the level that the list gives for each member; the header of the log shows the numbers of members and of levels and the floor of the list. It does not validate the denominators of its options for the threshold and for $\Gamma$; the header prints these options. For the two runs the numbers of roots, of members, of levels and of nodes in the logs are the expected ones, which stands against these cases; a wrong level of single members would not show in these fields (this last remark is ours). There is no independent expected value for the numbers of tasks and nodes.
```

### B19. `aB-inputs.tex`, base line 557

Place: B.5 provenance. Source: report 2.7, 2.11, 3, 4.2.

OLD (stays):

```latex
and \file{verification2/d5-engine-v4-check.md} (sha256 \sha{cc7d26cd\ldots d92e}).
```

ADDED AFTER:

```latex
The second document of the literature agent on (B) and (C), of 18 November 2026 (integer ranges, empty inputs, the fields of the stored logs): \file{literature/integer-ranges.md}, Sections 2.7, 2.11, 3 (findings F1 to F4 and F13) and 4.2.
```

### B20. `aB-inputs.tex`, base line 582

Place: B.6 computation (3): complete partitions scored and written. Source: report 4.4.

OLD:

```latex
$40{,}844{,}412$ complete partitions evaluated, $287{,}724$ reports,
```

NEW:

```latex
$40{,}844{,}412$ complete partitions evaluated, of which the logs count $945{,}636$ as written to the files of leaves, $287{,}724$ reports,
```

### B21. `aB-inputs.tex`, base line 594

Place: B.6 evidence, item "A second program": fields of the 156 logs, what the scripts read, floating point of leafcheck.py. Source: report 4.4, 2.9.

OLD:

```latex
Its first-level and leaf files were tested by the author's own scripts: every root covered exactly once; $305{,}741$ different complete partitions evaluated again from the definitions, with the reported ones exactly those above $f_1$.
```

NEW:

```latex
Its logs and its files of leaves were tested by the author's own scripts: every root covered exactly once; the $945{,}636$ lines of the files of leaves, which are $305{,}741$ different complete partitions, evaluated again from the definitions, with the reported ones exactly those above $f_1$. The stored record of the run is 156 logs in 26 archives, each log finished. By the audit of the engine by its author (18 November 2026) they show: $5{,}362$ ``roots with value $>$ tau'' in every log, the number of the pair-free orbits above $f_1$ in the list of level 4; the lines of every root from 0 to $5{,}361$, with all parts of its tasks and none twice; $85{,}862{,}480$ tasks in all; a number of nodes on every line of a root with tasks run, in all $4{,}313{,}910{,}692$; in the headers the two member lists of the kit, with 15 and 18 levels; in each of the 156 runs a count ``complete partitions written'' equal to the number of lines of its file of leaves and a count ``FOUND'' equal to the number of lines of its file of reports; and 0 in every counter that must be 0. The acceptance script \file{check_shards.py} printed ``COMPLETE AND CLEAN'' for the roots 0 to 58, with $287{,}724$ reports, and for the roots from 59, with none. It does not read the node counts and has no expected number of roots or of members, and \file{leafcheck.py} does not compare its number of lines with the logs: the author read these fields on that day. The script \file{listcmp.py} printed ``orbits in both lists: 1161; only in my list: 0; only in the solvers list: 0''. The evaluation in \file{leafcheck.py} is made in floating point of 32 and of 64 bits. By the same audit it is exact: the numbers in the part of 32 bits are integers of at most 31, the sum over the choices of kept blocks of a partition with $k$ blocks is an integer of at most $31\cdot2^k$, which is exact in 64 bits for $k\le48$, and $k\le11$ in the files of leaves; in a test of that day the unchanged functions of the script gave the results of an evaluation in integers of 64 bits on $4{,}425$ partitions, and those of an evaluation in the integers of Python for 149 totals and 62 sums for $\omega_5$.
```

### B22. `aB-inputs.tex`, base line 601

Place: B.6 "What the evidence does not cover", second engine: copies; two new items. Source: report 4.4, 3.1, 3.2 (F1 to F3, F7, F8, F12), 6.

OLD:

```latex
We found no report of a repetition of run (3).
```

NEW:

```latex
We found no report of a repetition of run (3); by the audit of the engine by its author, the archive of the engine holds further copies of $3{,}358$ pairs of a root and a part of its tasks, all with the same counters.
\item For the second engine, by tests of that audit: a thread count of 0 and an empty or shortened root file give logs that the acceptance script accepts as complete, and the engine accepts a member list made from a shortened orbit file (Section~\ref{sec:B:H5}). For run (3) the fields named above stand against these cases: $5{,}362$ roots in every log, the numbers of nodes on the lines of the roots, the headers of the member lists. The numbers of members of the two lists of the kit ($18{,}356{,}408$ and $48{,}292{,}568$; these are reduced lists) have no independent count; they are fixed by the sha256 of the list files, which the kit tests when a machine is set up and not at each run. If the files of the reports cannot be opened, the engine runs on and writes none; \file{leafcheck.py} without a file of leaves, or with an empty one, prints its line of success; \file{listcmp.py} finds that two empty lists agree. For run (3) the numbers of lines stand against this: $945{,}636$ and $287{,}724$, equal to the counts of the logs, and $1{,}161$ orbits with $9{,}234{,}964{,}480$ partitions on both sides of the comparison. A selection of roots or of tasks that selects nothing ends with the exit status 0, and its log is not accepted by the acceptance script.
\item Two fields exist in no stored record of the second engine or of the program of the repository: the number of threads, for which the node counts stand, and an independent expected value for the numbers of tasks and nodes. The audit is by the author of the programs; its tests are single cases, and its ranges of the integers are arguments from the code with the largest values of the logs, not runs with range checks.
```

### B23. `aB-inputs.tex`, base line 609

Place: B.6 provenance. Source: report 2.7 to 2.10, 3, 4.4.

OLD (stays):

```latex
logs \file{literature/runs/hsearch8v2_list_*.zip};
```

ADDED AFTER:

```latex
the audit by its author, \file{literature/integer-ranges.md}, Sections 2.7 to 2.10, 3 (findings F1 to F3, F7, F8 and F12) and 4.4;
```

### B24. `aB-inputs.tex`, base line 644

Place: B.7 table of files: the report and its archive (sizes and sha256 computed with sha256sum on 18 November 2026). Source: report 7.

OLD (stays):

```latex
\path{literature/hsearch8-kit-v2.zip} & 132{,}369 & \texttt{95835215a46a5cdeaec00166904a5760b39a8eed766ce78b874246397f4c3023}\\
```

ADDED AFTER:

```latex
\path{literature/integer-ranges.md} & 49{,}260 & \texttt{7357852e375ab2ee7bc1d2a46bfa57022a6c0d6ae9013aed91b09f287a6829b1}\\
\path{literature/integer-ranges-tests.zip} & 44{,}413 & \texttt{7a6ea9cdcb929ef86fe833dd2278500d9397550ebe260b3c3a57a1eb9c21d9b6}\\
```

### J01. `checks/aJ-tpl-1.tex`, base line 3

Place: J, Claim C1, sources of the figures. Source: report 3, 4.1, 5.1.

OLD (stays):

```latex
\path{literature/baseline-reproduction.md}, Sections 4, 5, 7 and 8;
```

ADDED AFTER:

```latex
\path{literature/integer-ranges.md}, Sections 3, 4.1 and 5.1;
```

### J02. `checks/aJ-tpl-1.tex`, base line 5

Place: J, Claim C1, new paragraph after "Producer": fields of the stored logs. Source: report 4.1, 5.1, 3.1.

OLD (stays):

```latex
Build: \texttt{g++ -O3 -march=native -std=c++17 -pthread}.
```

ADDED AFTER:

```latex


\paragraph{Fields of the stored logs.} From \path{literature/integer-ranges.md}, Section 4.1; this is the audit of the programs by their author, of 18 November, whose script \texttt{runs\_table.py} reads the logs in the archive. All four logs of \texttt{d4bb} show ``threads 4'' and the largest value 11{,}475{,}615{,}744 of a leaf. In the order roots used, partitions of level 3 in the table and in the root file, tasks, nodes, leaves: \path{logs/d4_L40.log} has 13, 20{,}048, 2{,}699, 17{,}984{,}631, 6{,}728; \path{logs/d4_L56.log} has 14, 21{,}392, 3{,}285, 343{,}525{,}627, 530{,}680; \path{logs/d4_L72.log}, the run of the claim, has 93, 181{,}104, 19{,}953, 6{,}791{,}056{,}166, 16{,}671{,}664; \path{logs/d4_L72_kernel.log} has 93, 181{,}104, 7{,}840, 1{,}265{,}421{,}661, 3{,}612{,}910. The numbers of roots and of partitions are those that the author's new program \texttt{rootcheck3.py} computes from the definition for the root file (585 lines, 1{,}380{,}304 partitions; parameters 40, 56, 72 and 104). For tasks, nodes and leaves the audit has no expected values of its own; it names the record of the repository \cite{Y} for the parameter 72 (93 roots, ``6.79 B'' nodes, 16{,}671{,}664 leaves). No acceptance script reads these logs. By a test of the audit, \texttt{d4bb} with a thread count of 0 prints its result line without a search; the log then shows ``threads 0'' and 0 nodes. The stored log of \texttt{d3table} shows ``threads: 4'' and ``unset entries: 0'' (read for this appendix; by a test of the audit the program, started with a thread count of 0, writes a table of unset entries and prints ``done'').
```

### J03. `checks/aJ-tpl-1.tex`, base line 20

Place: J, Claim C1, table of files: the logs of the two other runs. Source: report 4.1.

OLD (stays):

```latex
M literature/baseline-code-logs.zip :: logs/d4_L72_kernel.log | log of the second run, with the kernel symmetry
```

ADDED AFTER:

```latex
M literature/baseline-code-logs.zip :: logs/d4_L40.log | log of the run with the parameter 40
M literature/baseline-code-logs.zip :: logs/d4_L56.log | log of the run with the parameter 56
```

### J04. `checks/aJ-tpl-1.tex`, base line 32

Place: J, Claim C1, table of files: the archive of the audit. Source: report 5.1, 7.

OLD (stays):

```latex
M literature/d4-lists-orbits.zip :: F4760.orbits_solvers_format | all level-4 orbits above 4760 (291 lines; the 11 optimal orbits at 4788 come first)
```

ADDED AFTER:

```latex
F literature/integer-ranges-tests.zip | scripts and logs of the audit of 18 November by the author of the programs (Claims~\ref{C:H4} to~\ref{C:MAX})
M literature/integer-ranges-tests.zip :: rootcheck3.py | computes a root file of level 3 again from the definition
M literature/integer-ranges-tests.zip :: rootcheck3_317.log | its log for the root file of this claim
M literature/integer-ranges-tests.zip :: rootcheck3_80576.log | its log for the root file of the list builder of Claim~\ref{C:d4}
M literature/integer-ranges-tests.zip :: runs_table.py | reads the fields of the stored logs behind Claims~\ref{C:H4} to~\ref{C:MAX}
M literature/integer-ranges-tests.zip :: runs_table.log | its log
```

### J05. `checks/aJ-tpl-1.tex`, base line 52

Place: J, Claim C2, sources of the figures. Source: report 3, 4.2.

OLD (stays):

```latex
\path{literature/rerun-d5-runbook.md}; \path{literature/d5-engine.md}, Sections 1 and 7;
```

ADDED AFTER:

```latex
\path{literature/integer-ranges.md}, Sections 3 and 4.2;
```

### J06. `checks/aJ-tpl-1.tex`, base line 54

Place: J, Claim C2, new paragraph after "Producer": fields of the stored logs. Source: report 4.2.

OLD (stays):

```latex
The repository's own first 20 ranges were made with the older version \texttt{bb5Z} of the program.
```

ADDED AFTER:

```latex


\paragraph{Fields of the stored logs.} From \path{literature/integer-ranges.md}, Section 4.2 (18 November; by the literature agent, which ran \texttt{bb5V} again and wrote \texttt{hsearch}). The rerun has 58 logs for the 57 ranges, one range twice. All 58 show 291 roots, 43{,}500 tasks in all, 23{,}848{,}160 partitions on the 9 levels of the member list, 0 violations and 0 consistency failures. The acceptance script \texttt{compare\_rerun.py} reads the nodes, the leaves, the roots, the task total, the list size, the counters of the self-tests and the settings of the bounds of every range and compares them with the repository's logs. Run again on that day on the three archives of logs, it printed ``repository chunks: 57; rerun and compared: 57; with differences: 0'', ``rerun nodes 71462105356 (repository total 71462105356)'' and ``RESULT: COMPLETE AND IDENTICAL''. The logs of \texttt{bb5V} do not print the thread count. \texttt{hsearch} at 4760: each of the two logs of Table~\ref{tab:J:C2} shows 291 ``roots with value $>$ tau'', a member list of 23{,}848{,}160 members on 9 levels with the floor 11408506880 in its header, 291 root lines with no root left out and all tasks run (328{,}012 tasks and 7{,}017{,}088 nodes in version 2, 480{,}657 and 6{,}773{,}560 in version 6), 136 roots closed at the root, and the count ``FOUND'' 0. No acceptance script reads these two logs, and the logs of \texttt{hsearch} do not print the thread count.
```

### J07. `checks/aJ-tpl-1.tex`, base line 65

Place: J, Claim C2, table of files: the acceptance script. Source: report 1, 4.2.

OLD (stays):

```latex
F literature/rerun-d5-kit.zip | set-up, run and comparison scripts of the rerun
```

ADDED AFTER:

```latex
M literature/rerun-d5-kit.zip :: compare_rerun.py | the acceptance script of the rerun
```

### J08. `checks/aJ-tpl-1.tex`, base line 113

Place: J, Claim C3, sources of the figures. Source: report 3, 4.3, 5.1.

OLD (stays):

```latex
\path{literature/d4cuts-bytecmp-20261118.md}; \path{literature/d4cut4722-bytecmp.md};
```

ADDED AFTER:

```latex
\path{literature/integer-ranges.md}, Sections 3, 4.3 and 5.1;
```

### J09. `checks/aJ-tpl-1.tex`, base line 117

Place: J, Claim C3, new paragraph after "Comparisons and the second reader": fields of the stored logs of the first builder. Source: report 4.3.

OLD (stays):

```latex
its report is on revision 1 of the builder, on the difference to revision 2, and on the published lists.
```

ADDED AFTER:

```latex


\paragraph{Fields of the stored logs of the literature agent's builder.} From \path{literature/integer-ranges.md}, Section 4.3 (18 November; by the author of the builder). Floor 4720, revision 2, in \path{literature/d4list-F4720-run.zip}: the logs of all 40 shards, each with ``threads 4'', the parameter 140, 3{,}608 roots used, 8{,}499{,}884 partitions of level 3 in the table and in the root file, 197{,}311 tasks and 0 violations. Their node counts add up to 905{,}565{,}837{,}443; each contains the 253{,}321 nodes of the task generation, and the checker's number 905{,}555{,}957{,}924 counts these once. The smallest shard has 18{,}782{,}983{,}956 nodes. Complete partitions reached: 1{,}034{,}931{,}243; written: 2{,}468{,}153. The single runs of revision 1, in \path{literature/d4-lists-code-logs.zip}, each with ``threads 4'' and 0 violations, in the order parameter, roots used, partitions of level 3, tasks, nodes, complete partitions reached, written: floor 4740 (\path{logs/d4list_F4740.log}) 120, 720, 1{,}659{,}744, 43{,}757, 24{,}782{,}550{,}109, 23{,}640{,}009, 207{,}035; floor 4750 (\path{logs/d4list_F4750.log}) 110, 589, 1{,}385{,}008, 39{,}066, 4{,}808{,}605{,}358, 3{,}757{,}484, 105{,}557; floor 4760 (\path{logs/d4list_F4760.log}) 104, 358, 815{,}376, 14{,}156, 1{,}822{,}556{,}815, 1{,}272{,}951, 9{,}160. The numbers of roots and of partitions are those that \texttt{rootcheck3.py} (Table~\ref{tab:J:C1}) computes from the definition for the root file (3{,}608 lines, 8{,}499{,}884 partitions). \texttt{check\_shards.py} of the kit reads the thread count (at least 1), the shard header, the revision and the 0 violations, requires the same parameter, floor, roots, tasks, task-generation nodes and coverage of the root file in all shards, and compares the written partitions of every shard with the table of values of its log. It does not compare the numbers of roots and tasks with expected values, and it reads the node counts only to add them up. The single runs have no acceptance script. The audit counted the pair-free orbits of the list of floor 4720 again: 30{,}179 above 4722, 30{,}089 above 4723, 4{,}185 above 4740, 1{,}972 above 4750 and 291 above 4760.
```

### J10. `checks/aJ-tpl-1.tex`, base line 129

Place: J, Claim C3, table of files: the logs of the single runs and the acceptance script. Source: report 1, 4.3.

OLD (stays):

```latex
M literature/d4-lists-code-logs.zip :: d4canon2.cpp | the program of the canonical forms
```

ADDED AFTER:

```latex
M literature/d4-lists-code-logs.zip :: logs/d4list_F4740.log | log of the single run at floor 4740 (revision 1)
M literature/d4-lists-code-logs.zip :: logs/d4list_F4750.log | log of the single run at floor 4750 (revision 1)
M literature/d4-lists-code-logs.zip :: logs/d4list_F4760.log | log of the single run at floor 4760 (revision 1)
M literature/d4list-shard-kit-v2.zip :: check_shards.py | the acceptance script of the shards of floor 4720
```

### J11. `checks/aJ-tpl-1.tex`, base line 176

Place: J, Claim C4, sources of the figures. Source: report 3, 4.4.

OLD:

```latex
\path{literature/d5-engine.md}, Section 1; the row of the status board
```

NEW:

```latex
\path{literature/d5-engine.md}, Section 1; \path{literature/integer-ranges.md}, Sections 3 and 4.4; the row of the status board
```

### J12. `checks/aJ-tpl-1.tex`, base line 180

Place: J, Claim C4, new paragraph after "Second runs and checkers": fields of the stored logs of the second engine. Source: report 4.4.

OLD (stays):

```latex
its 1{,}161 orbits equal the solvers agent's list at that floor.
```

ADDED AFTER:

```latex


\paragraph{Fields of the stored logs of the second engine.} From \path{literature/integer-ranges.md}, Section 4.4 (18 November; by the author of the engine). The record is 156 logs in the 26 archives of Table~\ref{tab:J:C4}; every log is finished. ``Roots with value $>$ tau'': 5{,}362 in all 156 logs, the number of pair-free orbits above the floor in the level-4 list. Root lines: every root from 0 to 5{,}361 with all its task shards, no index above 5{,}361, no pair of a root and a shard twice. Tasks: for each root the shards add up to the task count of the root; 85{,}862{,}480 in all. Nodes: a count on every root line with tasks run; 4{,}313{,}910{,}692 in all. Member list in the header: for the roots 0 to 58, 18{,}356{,}408 members, 15 levels, floor 11374952448; for the roots from 59, 48{,}292{,}568 members, 18 levels, floor 11365365467. These are reduced lists; the audit has no independent count of their members, which are fixed by the sha256 of the list files of the kit. ``Complete partitions written'': 945{,}636 in all, equal in each of the 156 runs to the lines of its leaf file. ``FOUND'': 287{,}724 in all, equal in each run to the lines of its found file. The counters that must be 0 are 0. The acceptance script \texttt{check\_shards.py} of the kit, run for the two parts of the roots, printed ``PART 0-59 COMPLETE AND CLEAN (found 287724)'' and ``PART 59-5362 COMPLETE AND CLEAN (found 0)''. It reads the header, the task count and the tasks run of every shard of every root, the coverage of the range of roots and the counters that must be 0; it does not read the node counts and has no expected number of roots or of members. \texttt{leafcheck.py}: ``lines 945636''; with the found files, ``287724 lines, 75936 distinct partitions'' and no partition above the floor outside them; it does not compare its number of lines with the logs. \texttt{listcmp.py}: ``orbits in both lists: 1161; only in my list: 0; only in the solvers list: 0'', with 9{,}234{,}964{,}480 partitions on both sides. \texttt{foundcheck.py}: ``found files: 156; roots covered by their names: 5362''. The logs do not print the thread count, and there is no independent expected value for the numbers of tasks and nodes.
```

### J13. `checks/aJ-tpl-1.tex`, base line 196

Place: J, Claim C4, table of files: the scripts and the log of the final checks. Source: report 1, 4.4.

OLD (stays):

```latex
M literature/hsearch8-kit-v2.zip :: hsearch8.cpp | the second engine
```

ADDED AFTER:

```latex
M literature/hsearch8-kit-v2.zip :: check_shards.py | the acceptance script of its shards
M literature/hsearch8-kit-v2.zip :: leafcheck.py | evaluates the leaf files again and compares the found files with them
M literature/d5-engine-code-logs.zip :: logs/listfinal_full.log | log of the final checks of the list run
```

## 2. The proposed sentences for Claims C1 to C4 (`s7-claims.tex`; in `patch-P3-s7.py`, not in the main patch)

Old sentence or clause in full, new in full. The base lines are 16 (C1), 21 (C2), 26 (C3) and 31 (C4). Two more proposed sentences for these paragraphs, about the solvers agent's runs, are L08 and L09 in Section 3.

### S01. `s7-claims.tex`, base line 16

Place: Claim C1 (c), "The computation": the fields of the stored log. Source: report 4.1, 5.1.

OLD (in full):

```latex
whose best leaf has exactly $\frac{57}{160}$, on 832 leaves;
```

NEW (in full):

```latex
whose best leaf has exactly $\frac{57}{160}$, on 832 leaves (the stored log of this run shows 4 threads, these numbers of nodes and leaves, and the 93 roots with 181{,}104 partitions of level 3 that a new computation of the root file from the definition by the author of the programs expects; no acceptance script reads the log);
```

### S02. `s7-claims.tex`, base line 16

Place: Claim C1 (c), "Not covered": thread count 0, the root file. Source: report 3.2 (F5, F6), 5.1.

OLD (in full):

```latex
both programs ran on machines of one type; a check outside the project.
```

NEW (in full):

```latex
both programs ran on machines of one type; by tests of its author, the literature agent's search program prints its result line without a search when it is started with 0 threads, and it uses the values and the orbit sizes of its root file without a check (against this stand the 4 threads and the node count in the stored log and the new computation of the root file, which is by the author and not by a second agent); a check outside the project.
```

### S03. `s7-claims.tex`, base line 21

Place: Claim C2 (c), support (2): what the comparison reads, the fields of the 58 logs. Source: report 4.2.

OLD (in full):

```latex
Every counter equals the published logs;
```

NEW (in full):

```latex
Every counter equals the published logs, by a script of the literature agent that reads the nodes, the leaves, the roots, the task total and the list size of every range; all 58 stored logs of the rerun show 291 roots, 43{,}500 tasks and 23{,}848{,}160 members of the level lists, the numbers that the literature agent's own level-4 list gives, and 0 violations;
```

### S04. `s7-claims.tex`, base line 21

Place: Claim C2 (c), support (3): the fields of the two logs of the literature agent's engine. Source: report 4.2.

OLD (in full):

```latex
The literature agent's engine found nothing in two versions (7{,}017{,}088 and 6{,}773{,}560 nodes);
```

NEW (in full):

```latex
The literature agent's engine found nothing in two versions (7{,}017{,}088 and 6{,}773{,}560 nodes; each of the two stored logs shows the 291 roots and the 23{,}848{,}160 members that the level-4 list gives, a line with a node count for every root, and no report; no acceptance script reads them);
```

### S05. `s7-claims.tex`, base line 21

Place: Claim C2 (c), "Not covered": empty inputs, thread count. Source: report 3.2 (F1, F2, F13), 4.2.

OLD (in full):

```latex
there was no rerun without one of the symmetry rules (the lex-leader rule);
```

NEW (in full):

```latex
there was no rerun without one of the symmetry rules (the lex-leader rule); by tests of the literature agent, the repository's program and the literature agent's engine end with a clean log on an empty or shortened root file, and the engine also when it is started with 0 threads (the numbers of roots, tasks, members and nodes in the stored logs exclude this for the runs used here; the logs of both programs do not print the number of threads);
```

### S06. `s7-claims.tex`, base line 26

Place: Claim C3 (c), "Two builders": the fields of the stored logs, what the checker reads. Source: report 4.3, 5.1.

OLD (in full):

```latex
(40 shards on 20 machines, 905{,}555{,}957{,}924 nodes).
```

NEW (in full):

```latex
(40 shards on 20 machines, 905{,}555{,}957{,}924 nodes). Every stored log of these runs shows 4 threads, 0 violations of the self-check, and the number of roots (720 and 3{,}608) that a new computation of the root file from the definition by the author of the builder expects; the checker of the shards reads the thread count and the consistency of the shards and has no expected number of roots, tasks or nodes, and the single run has no acceptance script.
```

### S07. `s7-claims.tex`, base line 26

Place: Claim C3 (c), "Not covered": the orbit program and the comparison script on empty inputs. Source: report 2.5, 3.2 (F10, F11), 4.3.

OLD (in full):

```latex
Verifier 2 says of its tests that an orbit that is missing altogether would not be seen by them;
```

NEW (in full):

```latex
Verifier 2 says of its tests that an orbit that is missing altogether would not be seen by them; by tests of its author, the orbit program of the literature agent's builder reads the values without computing them again and accepts an empty input, and the script of the byte comparison calls empty files identical (against this stand the numbers of lines 30{,}179, 30{,}089 and 4{,}185 in the log of the comparison, the values that Verifier 2 derived again, and the agreement with the other builder, values included);
```

### S08. `s7-claims.tex`, base line 31

Place: Claim C4 (c): the fields of the stored logs of the second engine. Source: report 4.4.

OLD (in full):

```latex
reproduces the 1{,}161 orbits above the floor 4738.83, which contain the 962.
```

NEW (in full):

```latex
reproduces the 1{,}161 orbits above the floor 4738.83, which contain the 962; the 156 stored logs of that run show 5{,}362 roots, the number that the level-4 list gives, a line with a node count for every root and every part of its tasks, and 287{,}724 reports, the number of lines of the files of reports.
```

### S09. `s7-claims.tex`, base line 31

Place: Claim C4 (c), "Not covered". Source: report 4.4, 3.2 (F1, F2).

OLD (in full):

```latex
\emph{Not covered:} a check outside the project. \emph{Used by:} Corollaries~\ref{cor:MAX6} and~\ref{cor:GAP6}.
```

NEW (in full):

```latex
\emph{Not covered:} the acceptance script of the second engine does not read the node counts and has no expected number of roots or of members (its author read these fields on 18 November 2026); by tests of its author that engine writes the log of a complete run when it is started with 0 threads or with a shortened root file, which the fields just named exclude for this run; its logs do not print the number of threads; a check outside the project. \emph{Used by:} Corollaries~\ref{cor:MAX6} and~\ref{cor:GAP6}.
```

## 3. The two facts of the message of 18 November 2026 passed on by the orchestrator: sentences found, proposed wording (LIST ONLY, not in the patches)

All these sentences are about the solvers agent's programs or runs, in paragraphs that the helper for the solvers agent's programs is likely to change. So none of them is in `patch-P3.py` or `patch-P3-s7.py`. I verified for fact (b) that the archive is in the folder: `S/solvers/runs/d5_tau4740_1_f4740_1_g589_2_list_run2_orchestrator.zip`, 769,607 bytes, sha256 `bc21189e8f58cf9f42ac9e6afd3c42a520ed8aab5f615aea9117cf305dd2076d` (equal to the value of the message), 64 members: for each of the 16 shards a log, a meta file, a terminal output and a leaf file (`.above`), dated 12 November. I did not verify the message itself, and I know nothing about the state of the solvers agent's check or of its new runs of `d4search`; the wording says "awaited" and "outstanding" and gives no number.

| id | fact | file : base line | sentence in the base | proposed wording |
|---|---|---|---|---|
| L01 | (a) | `aB-inputs.tex` : 182 (B.3, "Not covered", GAP 2) | "The folder of the project holds the solvers agent's statement of its computation of $\max H_4$ (in three configurations) but no log file of these runs; the logs of its list runs are there." | keep, and add: "By a message of 18 November 2026 passed on by the orchestrator, the author of the program is running the three configurations again with the output kept and will publish the logs. They were awaited when this draft was closed; when they are in the folder, they are to be cited here as a second run of these configurations." |
| L02 | (b) | `aB-inputs.tex` : 602 (B.6, "What the evidence does not cover") | "The files of the second copy of run (1) are not in the folder of the project; that the two copies are identical is the statement of the status board, which names the common sha256 of the orbit file." | "The files of the second copy of run (1) are in the folder since 18 November 2026: `solvers/runs/d5_tau4740_1_f4740_1_g589_2_list_run2_orchestrator.zip` (sha256 bc21189e...076d), published by the orchestrator unchanged from 12 November (message of 18 November 2026 passed on by the orchestrator). The check of this copy by the solvers agent, like that of the first copy, was outstanding when this draft was closed. Until it is in, that the two copies are identical is the statement of the status board, which names the common sha256 of the orbit file." |
| L03 | (b) | `aB-inputs.tex` : 656 (B.7, table of files) | (row of `..._list_run1_runner3.zip`) | add below it the row `solvers/runs/d5_tau4740_1_f4740_1_g589_2_list_run2_orchestrator.zip`, 769,607 bytes, sha256 in full |
| L04 | (a) | `checks/aJ-tpl-1.tex` : 7 (Claim C1, "Second program") | "The command lines, the logs, the machine and the time of that run are not stated in the documents named above." | keep, and add: "By a message of 18 November passed on by the orchestrator, the solvers agent is running the three configurations again with the output kept and will publish the logs; they were awaited when this draft was closed." |
| L05 | (b) | `checks/aJ-tpl-1.tex` : 180 (Claim C4, "Second runs and checkers") | "List run: a second run on the orchestrator's machine with identical logs and the same sha256 of the orbit file; its logs are not in `solvers/runs/`." | "...; its logs are in the folder since 18 November, published by the orchestrator unchanged from 12 November (Table J.C4); the check by the solvers agent like run 1 was outstanding when this draft was closed." |
| L06 | (b) | `checks/aJ-tpl-1.tex` : 218 (Claim C4, "Kept, not kept") | "Not in the folder: list run 2 (on the orchestrator's machine)." | "List run 2 (on the orchestrator's machine) is in the folder since 18 November 2026, with its 16 leaf files; the check by the solvers agent like run 1 was outstanding when this draft was closed." |
| L07 | (b) | `checks/aJ-tpl-1.tex` : 188 to 189 (Claim C4, table of files) | (rows of list run 1) | add the row `F solvers/runs/d5_tau4740_1_f4740_1_g589_2_list_run2_orchestrator.zip` (the generator computes size and sha256) |
| L08 | (a) | `s7-claims.tex` : 16 (Claim C1 (c)) | "For this second computation the project's folder holds the statement of its author and the program, and no log of the runs." | "For this second computation the project's folder holds the statement of its author and the program, and no log of the runs; its author is running the three configurations again with the output kept, and these logs were awaited when this draft was closed." |
| L09 | (b) | `s7-claims.tex` : 31 (Claim C4 (c)) | "Two list runs on two machines with identical logs and orbit lists;" | "Two list runs on two machines with identical logs and orbit lists (the logs of the second are in the folder since 18 November 2026; the check by the solvers agent like run 1 was outstanding when this draft was closed);" |

Two more sentences become out of date through fact (b); I only point to them:

- `checks/aJ-tpl-1.tex` : 214, "List run 2, on the orchestrator's machine: time not stated." The meta files of the archive now give start and finish of every shard (shard 0: started 2026-11-12T05:36:24Z, finished 05:37:58Z, `threads=4`), so the time can be computed by the generator.
- `checks/aJ-tpl-5.tex` : 20 (not one of my files), "list run 2: not stated".

Ready `rep` lines for L01 to L09, in the style of the patches. I applied them on top of both patches on a fresh copy (`/tmp/paper-P3-test2`): no assertion failed, Appendix J regenerated (209,442 bytes), 301 pages, 0 "Overfull", 0 "undefined".

```python
import sys; P=sys.argv[1].rstrip('/')+'/'
def rep(f,old,new,count=1):
    t=open(P+f).read(); n=t.count(old); assert n==count,(f,old[:70],n); open(P+f,'w').write(t.replace(old,new))

# [L01] fact (a), aB-inputs.tex line 182 (B.3 "Not covered", GAP 2)
rep('aB-inputs.tex', r"""but no log file of these runs; the logs of its list runs are there.""", r"""but no log file of these runs; the logs of its list runs are there. By a message of 18 November 2026 passed on by the orchestrator, the author of the program is running the three configurations again with the output kept and will publish the logs. They were awaited when this draft was closed; when they are in the folder, they are to be cited here as a second run of these configurations.""")

# [L02] fact (b), aB-inputs.tex line 602 (B.6 "What the evidence does not cover")
rep('aB-inputs.tex', r"""\item The files of the second copy of run (1) are not in the folder of the project; that the two copies are identical is the statement of the status board, which names the common sha256 of the orbit file.""", r"""\item The files of the second copy of run (1) are in the folder since 18 November 2026: \file{solvers/runs/d5_tau4740_1_f4740_1_g589_2_list_run2_orchestrator.zip} (sha256 \sha{bc21189e\ldots076d}), published by the orchestrator unchanged from 12 November (message of 18 November 2026 passed on by the orchestrator). The check of this copy by the solvers agent, like that of the first copy, was outstanding when this draft was closed. Until it is in, that the two copies are identical is the statement of the status board, which names the common sha256 of the orbit file.""")

# [L03] fact (b), aB-inputs.tex, table of files of B.7: a row for the archive (769,607 bytes; sha256sum on 18 November 2026)
rep('aB-inputs.tex', r"""\path{solvers/runs/d5_tau4740_1_f4740_1_g589_2_list_run1_runner3.zip} & 768{,}372 & \texttt{2a37510e8ff337ea5db9d88b0ddbda7f04b2cc31a9c8bd07f528c2bf2c4194c7}\\
""", r"""\path{solvers/runs/d5_tau4740_1_f4740_1_g589_2_list_run1_runner3.zip} & 768{,}372 & \texttt{2a37510e8ff337ea5db9d88b0ddbda7f04b2cc31a9c8bd07f528c2bf2c4194c7}\\
\path{solvers/runs/d5_tau4740_1_f4740_1_g589_2_list_run2_orchestrator.zip} & 769{,}607 & \texttt{bc21189e8f58cf9f42ac9e6afd3c42a520ed8aab5f615aea9117cf305dd2076d}\\
""")

# [L04] fact (a), checks/aJ-tpl-1.tex line 7 (Claim C1, "Second program")
rep('checks/aJ-tpl-1.tex', r"""The command lines, the logs, the machine and the time of that run are not stated in the documents named above.""", r"""The command lines, the logs, the machine and the time of that run are not stated in the documents named above. By a message of 18 November passed on by the orchestrator, the solvers agent is running the three configurations again with the output kept and will publish the logs; they were awaited when this draft was closed.""")

# [L05] fact (b), checks/aJ-tpl-1.tex line 180 (Claim C4, "Second runs and checkers")
rep('checks/aJ-tpl-1.tex', r"""its logs are not in \texttt{solvers/runs/}.""", r"""its logs are in the folder since 18 November, published by the orchestrator unchanged from 12 November (Table~\ref{tab:J:C4}); the check by the solvers agent like run 1 was outstanding when this draft was closed.""")

# [L06] fact (b), checks/aJ-tpl-1.tex line 218 (Claim C4, "Kept, not kept")
rep('checks/aJ-tpl-1.tex', r"""Not in the folder: list run 2 (on the orchestrator's machine).""", r"""List run 2 (on the orchestrator's machine) is in the folder since 18 November 2026, with its 16 leaf files; the check by the solvers agent like run 1 was outstanding when this draft was closed.""")

# [L07] fact (b), checks/aJ-tpl-1.tex, table of files of Claim C4: a row for the archive
rep('checks/aJ-tpl-1.tex', r"""F solvers/lists/d5list_tau4740_1_f4740_run1_runner3.zip | orbit file and reports of list run 1
""", r"""F solvers/runs/d5_tau4740_1_f4740_1_g589_2_list_run2_orchestrator.zip | list run 2 (the orchestrator's machine): logs, meta files and the 16 leaf files; in the folder since 18 November, unchanged from 12 November
F solvers/lists/d5list_tau4740_1_f4740_run1_runner3.zip | orbit file and reports of list run 1
""")

# [L08] fact (a), s7-claims.tex line 16 (Claim C1 (c), "A second program")
rep('s7-claims.tex', r"""For this second computation the project's folder holds the statement of its author and the program, and no log of the runs.""", r"""For this second computation the project's folder holds the statement of its author and the program, and no log of the runs; its author is running the three configurations again with the output kept, and these logs were awaited when this draft was closed.""")

# [L09] fact (b), s7-claims.tex line 31 (Claim C4 (c))
rep('s7-claims.tex', r"""Two list runs on two machines with identical logs and orbit lists;""", r"""Two list runs on two machines with identical logs and orbit lists (the logs of the second are in the folder since 18 November 2026; the check by the solvers agent like run 1 was outstanding when this draft was closed);""")
```

## 4. Statements of the paper about these programs or runs that the report contradicts or makes more precise

"Corrected" says whether the patch changes the paper.

| no | paper (base) | report | corrected by the patch? |
|---|---|---|---|
| E1 | `aB-inputs.tex`:396, `checks/aJ-tpl-1.tex`:168, `s7-claims.tex`:26: the first builder at the floor 4720 has "905,555,957,924 nodes" | Section 4.3: "sum 905,565,837,443; ... task generation 253,321". Not a contradiction: the 40 shard logs add up to 905,565,837,443, each contains the 253,321 nodes of the task generation, and 905,565,837,443 − 39 × 253,321 = 905,555,957,924 (I checked the arithmetic; `check_shards.log`, quoted in `runs_table.log`, prints the same subtraction). | Made precise in B10 and J09. The number of the paper stays. s7 keeps the number without the remark. |
| E2 | `aB-inputs.tex`:582: run (3) has "40,844,412 complete partitions evaluated"; :594: "305,741 different complete partitions evaluated again from the definitions" | Section 4.4: "complete partitions written: sum 945,636; equal to the lines of the leaf file in each of the 156 runs"; `leafcheck.py`: "lines 945636". The files of leaves hold 945,636 lines (305,741 different partitions), not all 40,844,412 scored partitions; only those lines were evaluated again. (`literature/d5-engine.md`, Section 6, item 13: a scored partition is written to the leaf file if its upper bound is above the threshold minus 1/2, "plus every 1000th of the others per thread".) | Made precise in B20, B21, J12. The paper does not state the rule of item 13; it now says how many were written. |
| E3 | `aB-inputs.tex`:594: "every root covered exactly once"; :601: "We found no report of a repetition of run (3)." | Section 4.4: in the 26 archives of `literature/runs/` every (root, shard) pair occurs once; "The same run is in `d5-engine-code-logs.zip` with further copies of 3,358 (root, shard) pairs; all copies have the same counters." | Made precise in B22. The report does not call the copies a second run, and neither does the patch. |
| E4 | `aB-inputs.tex`:594: "Its first-level and leaf files were tested by the author's own scripts" | Section 4.4: `check_shards.py` "does not read the node counts, and it has no expected number of roots or of list members"; `leafcheck.py` "does not compare its number of lines with the logs (done today)". | Made precise in B21, B22, J12, S09. |
| E5 | `aB-inputs.tex`:115: `d3orbits` and its file of the 585 orbit representatives "were not checked by a second agent of the project"; :180: the root file of the run at $L=72$ "was made and checked by the literature agent's programs only" | Section 5.1: both root files computed again from the definition by a new program of the same author (`rootcheck3.py`), all checks passed. Both sentences of the paper stay true: the new check is by the author. | Made precise in B02, B06 (and B05, B11, J02, J09 use its numbers as the "expected" values). |
| E6 | `aB-inputs.tex`:237 and `s7-claims.tex`:26: the lists of the floors 4750 and 4760 "are the first lines of the same files" | Section 4.3: the literature agent's builder also made single runs (revision 1) at the floors 4750 and 4760, with stored logs; their pair-free lines are identical to the cuts of the list of the floor 4720, and to the solvers' list of the floor 4750 and its cut at 4760. | Added in B12 and J09, J10. The sentences on "first lines" stay. |
| E7 | `checks/aJ-tpl-1.tex`:115: says which revision built the floor 4720 (revision 2) and not which built the floor 4740 | Section 4.3: the floors 4740, 4750 and 4760 are single runs of revision 1. | Added in B12, J09, J10. |
| E8 | `checks/aJ-tpl-1.tex`:44: "all runs with 4 threads (Section 4 of the report)", from a document; `aB-inputs.tex` does not name the thread count | Section 4.1: the field "threads 4" is in each of the four stored logs (I read `logs/d4_L72.log` myself: "tasks: 19953 (depth 3), threads 4, kernel symmetry off"). | Field named in B04, B05, J02. |
| E9 | `aB-inputs.tex`:541 and `s7-claims.tex`:21: "Every counter equals the published logs" | Section 4.2: names the script (`compare_rerun.py`), what it reads, its three result lines of 18 November, and the fields of all 58 logs. The logs do not print the thread count. | Added in B16, J06, S03. |
| E10 | `aB-inputs.tex`:531: the two runs of `hsearch` at 4760 "found nothing" | Section 4.2: fields of the two logs; "Acceptance script: none for these two logs". | Added in B15, B18, J06, S04. |
| E11 | the paper (`aB-inputs.tex`:112 to 115) knows the table of level 3 as byte-identical with Verifier 2's table and with the table that the audit of the repository reproduced; for the solvers agent's table "only the statement of" its documentation | Section 5.1: the table "is byte-identical to the table that the outside repository's program reads and to the solvers' (earlier documents [L])"; finding F9: "identical to the tables of two other parties". **This contradicts the paper** and the literature agent's own earlier words (`literature/credit-and-review.md`, line 171: "for the other I have only the statement of `solvers/README.md`"). The sha256 of the table (`374f617f...`) occurs in two `.md` documents of the folder only: the report itself and `verification2/d4list-source-check.md`. | Not adopted. B02 names Verifier 2's table only. See also U1 below. |
| E12 | (no statement of the paper) | Result 1 of the report: "For every such run a field of its stored log shows that the work was done". Its Section 4.4 ends with "Two fields do not exist", and for the level of a single member of a member list (finding F3) the field that the report names, the header of the log, cannot show the defect. | B18 says this for the level of single members and marks the remark as ours. See Section 7. |

## 5. Numbers of the paper about these runs that differ from the table of the report

Only the first is a number of the report's table. The others are differences between the paper and a stored log that I met while checking; the report's table has no value for them.

| no | where in the base | paper | report or log |
|---|---|---|---|
| N1 | `aB-inputs.tex`:396; `checks/aJ-tpl-1.tex`:168; `s7-claims.tex`:26 | 905,555,957,924 nodes (floor 4720) | report, Section 4.3: 905,565,837,443 (sum of the 40 shard logs, with the 253,321 task-generation nodes in each). Both right; see E1. |
| N2 | `aB-inputs.tex`:582 | 40,844,412 complete partitions evaluated | report, Section 4.4: 945,636 "complete partitions written". Two different counts; see E2. |
| N3 | `checks/aJ-tpl-1.tex`:44 and :46 | `d4bb` with the parameter 72: "66 s" (from `baseline-reproduction.md`) | the stored log `logs/d4_L72.log` ends with "elapsed 67.8 s" (`real 1m7.862s`). Not in the report. Not changed. |
| N4 | `checks/aJ-tpl-1.tex`:105 | rerun: 103.7 + 58.3 + 69.0 = "231.0 minutes" | `runs_table.log`, part C (output of `compare_rerun.py`): "rerun chunk time 230.8 min". Not in the report's text. Not changed. |
| N5 | `aB-inputs.tex`:541, `s7-claims.tex`:21 | "for the 37 chunks the authors ran with the same engine the logs are identical line by line" | `runs_table.log`, part C: "duplicates: 1; bb5V-vs-bb5V logs fully identical: 38". Consistent if the range that was run twice is one of the 37; I did not check which range it is. Not changed. |

Every other number of the paper about these runs that the report's table also has is equal: roots, nodes and leaves of the four runs of `d4bb`; 3,608 roots, 197,311 tasks, 1,034,931,243 and 2,468,153 for the floor 4720; 720 roots, 24,782,550,109 nodes and 207,035 written for the floor 4740; 37,868 and 34,810 orbits; the five numbers of lines of Claim C3; 43,500 tasks, 71,462,105,356 nodes, 291 roots and 23,848,160 members of the rerun; 328,012 and 7,017,088, 480,657 and 6,773,560 for the two runs of `hsearch` at 4760; 5,362 roots, 85,862,480 tasks, 287,724 reports, 75,936 partitions and 1,161 orbits of the list run. One check of my own on the last: the files of reports of the 26 archives have 287,724 lines, 82,076 different lines and 75,936 different partitions after the blocks are numbered in the order of first occurrence; `listfinal_full.log` prints both 75,936 ("distinct partitions") and 82,076 ("distinct labelled partitions"), and the paper's 75,936 is the number of partitions.

## 6. Statements that I could not source, or that are not from the report

| no | statement | status |
|---|---|---|
| U1 | Report, Section 5.1 and finding F9: the table of level 3 is byte-identical "to the solvers'" table. | Not found in any document; contradicted by `literature/credit-and-review.md`, line 171. Not used. Someone should ask the literature agent whether "Verifier 2's" is meant. |
| U2 | The message of 18 November 2026 passed on by the orchestrator (facts (a) and (b)). | I have only the text of my assignment. For (b) the archive and its sha256 are confirmed; for (a) nothing can be confirmed. All sentences are in Section 3, list only. |
| U3 | B02 and J02: the stored log `logs/d3table.log` shows "threads: 4" and "unset entries: 0". | Not from the report (its finding F9 names no field of this log). Read by me in `literature/baseline-code-logs.zip`; marked "looked up by us" and "read for this appendix". |
| U4 | B02: the table of the runs "is the file that Verifier 2's program gives byte for byte"; B13: "the values that Verifier 2 derived again for every line". | From the paper itself (`aB-inputs.tex`:112 and :408), not from the report. |
| U5 | B18: "a wrong level of single members would not show in these fields (this last remark is ours)". | My remark; the report names the header of the log as the field for finding F3. |
| U6 | B20: "of which the logs count 945,636 as written to the files of leaves". | The number is the report's (Section 4.4). That the written partitions are a part of the 40,844,412 scored ones is from `literature/d5-engine.md`, Section 6, item 13, and from `run.sh` of the kit (`-leaves ... -leafnear 1 2`). |
| U7 | The report's programs list (Section 1 and `inventory.json`) names `hsearch2.cpp`. By `checks/aJ-tpl-1.tex`:56 the runs of version 2 were made with `hsearch2_rev1.cpp`, "which differs from `hsearch2.cpp` by one test option". | The report does not name `hsearch2_rev1.cpp`. The patch says "the versions 2 and 6 were compared with version 8 by reading" (Section 6 of the report) and nothing about the revision. |
| U8 | The outcomes of the tests of Section 3.1 of the report. | I did not run any of them again. I read the logs named at the top. The paper states them as tests of the audit by the author. |
| U9 | Report, Section 2.9: "In the leaf files $k\le11$ [T]". | `leafcheck_inttest.log` names three leaf files (largest $k$ 10, 11, 10). Whether all leaf files of the list run were read for this is not in the log. B21 states it as the audit's statement. |

Left out on purpose (in the report, not in the patch): the crashes on a thread count of −1 and on a block number out of range (no result line is printed); the option `-kmax` of `d4list`; `d3canon` with 0 threads; the details of `mklist` (Section 2.8); the Python checkers of level 4 (Section 2.6) and the audit scripts (Section 2.10), whose verdict is "exact"; compiler and machine (Section 6).

## 7. Findings of the report that concern a run behind a claim and for which NO stored field shows that the work was done

The report's own answer (end of Section 4): "No run behind C1 to C4 lacks a field that shows the work done. Two fields do not exist: the thread count in the logs of `hsearch` and of `bb5V` (the node counts stand for it), and an independent expected number for tasks and nodes." Read against its own tables, the list is longer. For the orchestrator:

1. **Thread count, `hsearch` (C2 check at 4760; C4 list run) and `bb5V` (C2 rerun): no stored record prints it.** Finding F1 (0 threads give the log of a clean, complete run, and `check_shards.py` says "COMPLETE AND CLEAN") is excluded only through the node counts on the root lines. No acceptance script reads the node counts (item 6).
2. **No independent expected value for tasks and nodes, for any run of C1 to C4.** C1: only the digits that the repository prints. C2 rerun: the repository's own logs. C3 and C4: none.
3. **C4, finding F3: the numbers of members of the two reduced member lists (18,356,408 and 48,292,568) have no independent count.** They are fixed by the sha256 of the list files in the kit, which is tested at set-up and not at each run. The log has the header (members, levels, floor); the expected full lists would have 287,691,936 and 760,434,336 members.
4. **C2 and C4, finding F3, the level of a single member of a member list: no field.** The engine accepts a member whose level index is out of range or changed, without a message. The field that the report names (the header: members, levels, floor) does not change in that case. This is my reading; the report counts F3 as covered by the header. What stands against it is the way the lists were made (`mklist`, from the orbit files of C3) and the sha256 of the list files.
5. **C1 and C3, finding F6, the values and orbit sizes on the lines of the root file: no field of a log.** `d4bb` and `d4list` use them without a check, and the completeness test counts with them. What stands against it is the new check `rootcheck3.py` on the two published root files (by the author, 18 November) and, for the root file of the list builder, Verifier 2's earlier test. The log of a run of `d4bb` records no hash of the root file that it read (for the run of `d4list` at the floor 4720 the archive has `sha256.txt`).
6. **No acceptance script at all** for: the four logs of `d4bb` (C1); the two logs of `hsearch` at 4760 (C2); the single runs of `d4list` at the floors 4740, 4750 and 4760 (C3). And the existing scripts do not read these fields: `check_shards.py` of the d4list kit has no expected number of roots or tasks and reads the node count only to add it up (C3); `check_shards.py` of the hsearch8 kit does not read the node counts and has no expected number of roots or of members (C4); `leafcheck.py` does not compare its number of lines with the logs (C4). All these fields were read once, on 18 November, by the author's script `runs_table.py`.
7. **C3, finding F10, `d4canon2` does not compute the values again: no field.** What stands against it: `d4list` computes $N_{30}$ of every written partition itself, `check_shards.py` compares the written partitions with the table of values of the log, Verifier 2 derived the values of the 37,868 lines again, and the cut lists are byte-identical with the second builder's, values included.
8. **C1 and C3, finding F9, `d3table` with 0 threads prints "done" over a table of unset entries.** The report names no field. There is one: the stored log `logs/d3table.log` shows "tasks: 877, threads: 4" and "unset entries: 0" (found by me; now in B02 and J02). The table itself (764 MB) is not in the folder.
9. **C2 rerun, the envelope file.** Tested: an empty envelope file (exit 0, "total tasks generated: 0"), which the field "total tasks 43,500" excludes. A shortened envelope file was not tested, and the report names no field that shows how much of the envelope was read (my remark). The acceptance compares with the repository's logs, so it shows that the rerun did what the published run did.

## 8. Where the three orders of the orchestrator are carried out

| order | places |
|---|---|
| (1) the field of the stored log, with its value, wherever an acceptance or a result line is cited; "no acceptance script reads it" where the report says so | C1: B04, B05, J02, S01. C2: B15, B16, J06, S03, S04. C3: B10, B11, B12, J09, S06. C4: B20, B21, J12, S08. |
| (2) limits: what no acceptance script reads; thread count 0; empty or cut input; a selection that selects nothing; with what excludes it | C1: B06, B07, S02 (and B02 for the table). C2: B17, B18, S05. C3: B13, S07. C4: B22, S09. |
| (3) integer ranges and floating point, per program, where Appendix B describes the program | `d3table`, `d3orbits`: B01. `d4bb`: B05. `d4list`: B09. `d4canon2`: B13. `bb5V`: B17. `hsearch`: B15. `leafcheck.py` (floating point): B21. |
| provenance and files | B03, B08, B14, B19, B23, B24; J01, J03, J04, J05, J07, J08, J10, J11, J13. |
