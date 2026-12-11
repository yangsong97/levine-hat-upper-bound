# Runbook, kit version 2: sharded run of `d4list` (complete list of $d=4$ partitions above a floor)

Owner: literature agent. Method, proofs and results: `literature/d4-lists.md`. Kit: `literature/d4list-shard-kit-v2.zip`
(a new file; `literature/d4list-shard-kit.zip`, version 1, is unchanged and stays valid for the runs made with it,
together with `literature/d4list-check-extra.zip`). Use version 2 for every new floor.

**Correction after publication** (this document = `RUNBOOK.md` of the zip plus this block; the zip is unchanged).
The sentence below "the root file covers every $L\le140$" is too cautious: the root file is complete for every
$L\le142$, i.e. down to floor 4718. Tested with the kit binary: $L=141$ and $L=142$ start normally (log line
`d=3 partitions with 15*loss < L: 8499884 in table, 8499884 in orbit file`; 212,796 and 220,181 tasks), $L=143$
stops with `root list incomplete` and exit code 1. Verifier 2 states the same limit
(`verification2/d4list-source-check.md`, verdict table). Runs made so far with this kit: floor 4720 ($L=140$, $M=40$),
`literature/d4list-F4720-run.zip`.

## What is new against version 1

| Weakness of version 1 | Version 2 |
|---|---|
| an unrecognised option was read as the thread count (a mistyped option gave 0 threads and a "finished" log) | `d4list` revision 2 stops with exit code 2 on anything that is not a known option or a thread count from 1 to 256 |
| a dump file that could not be opened was silent | revision 2 stops with exit code 2 if a dump file cannot be opened or written |
| the dump threshold was not in the log; the log listed only the 25 largest values | the log has the line `dump: complete partitions with 13440*H_4 > F are written to ...` and lists **every** value above the floor with the number of complete partitions reached; the complete table of values is written next to the dump (`shard_<M>_<r>.values`), not into one file per directory |
| `progress.txt` always said `exit 0` (the `$?` was taken after a `$(date)`) | `run_shards.sh` records the real exit code and stops at the first shard that fails |
| `check_shards.py` did not see any of this; a second script was needed | `check_shards.py` version 2 contains all checks of the extra checker, and for every shard the equality "dump = table of values above the floor", for all values, not only the 25 largest |
| the steps after the run were typed by hand | `finish.sh` does them: checks, merge, orbit reduction, pair-free files, prefix test against the published list above 4730, check sums, the two zips |

**`d4list.cpp` revision 2** (sha256 in `SHA256SUMS.sources`) = revision 1 (sha256 `541f74e5…e17cae3d`, the source that
Verifier 2 read completely, `verification2/d4list-source-check.md`) plus the six hunks of `d4list_rev1_rev2.diff`:
option parsing (1 line replaced by 3), opening and closing of the dump files (2 lines), three `printf` lines after
the task generation, the name of the values file, and the loop that prints the table of values. No line that
places a label, computes a bound, discards a node, scores a partition or decides whether it is written is touched.
Evidence: the smoke test of `setup.sh` (floor 4780 in two shards) gives the node total and the check sum of the
merged list of version 1; at $L=96$ in three shards the dump of every shard is identical to the dump of the same
shard made with the version 1 kit, and the logs differ only by the two new lines; with a dump threshold of 4700
at $L=96$ (63 values above it) the table in the log, the values file and the dump agree.

## What a shard is

`d4list` cuts the search into tasks (root pattern plus the blocks of the first three outside labels). The task
list is generated deterministically from the root file and $L=4860-F$, so it is identical on every machine. With
`-shard M r` a run processes exactly the tasks with index $\equiv r\pmod M$. The $M$ runs $r=0,\dots,M-1$ together are
one complete search. Each run writes its own log, dump files and values file.

## Requirements

Linux, `g++` (C++17), `python3`, `unzip`, `zip`; 4 threads; 3 GB of memory; 2 GB of disk. No AVX-512 needed.

## Steps on every machine

```bash
S=~/.factory/spaces/id-e7ad6d36/docs/literature
mkdir -p ~/work && cd ~/work && unzip -o -q $S/d4list-shard-kit-v2.zip     # creates ~/work/d4list-shard-kit-v2/
bash ~/work/d4list-shard-kit-v2/setup.sh
```

`setup.sh` checks the sources against `SHA256SUMS.sources`, builds four programs, regenerates the exhaustive $d=3$
table (`d3_scores.bin`, 764 MB, about 30 s) and the root file (`roots_80576.txt`, 3,608 orbit representatives, about
2 min), checks both against SHA-256 sums, runs the complete search at floor 4780 in two shards through
`check_shards.py` (expected: 44,207,086 nodes, 1,548 partitions written, check sum of the merged list) and tests
that the program refuses a mistyped option and a dump file it cannot open. It must end with `SETUP OK`; otherwise
stop and report the output. (A machine that has the version 1 kit may copy `d3_scores.bin` and `roots_80576.txt`
from it into the new directory before `setup.sh`; they are checked, not rebuilt.)

Then start this machine's shards as one background job:

```bash
nohup bash ~/work/d4list-shard-kit-v2/run_shards.sh <L> <M> <r> [<r> ...] > ~/work/run_shards.out 2>&1 &
```

$L=4860-F$; the root file covers every $L\le140$ (the program refuses to run otherwise). Resumable: repeat the same
command; finished shards are skipped, an interrupted one starts again. Progress:
`~/work/d4list-shard-kit-v2/out/F<floor>/progress.txt`, one line per shard with its exit code, last line
`ALLDONE ...`; a line `SHARD r FAILED` means the script stopped there. `THREADS=n` in the environment changes the
thread count (default 4).

Example for floor 4720 ($L=140$) on four machines, $M=16$: machine $k$ ($k=0,\dots,3$) runs
`run_shards.sh 140 16 k k+4 k+8 k+12`.

## After the last shard

Copy the directories `out/F<floor>` of the other machines next to the kit of one machine (any names), then:

```bash
cd ~/work/d4list-shard-kit-v2 && bash finish.sh <L> <M> out/F<floor> <dir of machine 2> [...]
```

It must end with `FINISH OK: floor <F>`. It writes `out/F<floor>-result/` and two zips next to the kit:
`d4list-F<floor>-run.zip` (orbit files in both formats, their pair-free parts, all shard logs, stderr files and
values files, `progress.txt`, `check_shards.log`, `d4canon2.log`, `sha256.txt`) and `d4list-F<floor>-leaves.zip` (the
merged list of written partitions). Publish the first as `literature/d4list-F<floor>-run.zip`, the second as
`literature/d4list-F<floor>-leaves.zip` if it is below 20 MB, and report the last ten lines of the output.

What `finish.sh` requires, in this order: `check_shards.py` (below); `d4canon2` with 0 leaves inconsistent with
their orbit's value or stabiliser; the two pair-free files of equal length; the published list above 4730 (in the
kit, `ref/`) is a prefix of the new orbit file in both formats (for a floor of 4730 or more: the new file is a
prefix of it).

`check_shards.py M merged dir [dir ...]` requires, for every shard $0..M-1$ exactly once: a finished log of revision
2 with the right shard header, kernel rule and refined rule on, 0 violations of the refined inequality, a thread
count of at least 1, the dump line with the strict threshold $F=4860-L$; the same $L$, roots, tasks,
task-generation nodes and root-file coverage in all shards; exactly one dump file per thread, well-formed lines
(33 integers, a restricted-growth string with the stated number of blocks), as many lines as the log reports,
every value above the floor; **the dump has exactly the values, with exactly the numbers of lines, that the log
lists as reached above the floor**, and agrees with the values file, which must add up to the number of complete
partitions reached; nothing but progress lines on stderr; no partition written twice. It prints the node total
(task-generation nodes counted once), the range of written values and the sha256 of the merged list.

Tests of the checker (owner): it passes on an untouched three-shard run and fails on eight tampered copies: a
thread file removed with the log's count adapted; one line removed; thread count 0 in the log; a written value
below the floor; refined rule off; the lowest level removed from a dump with the count adapted; the lowest level
removed from the dump and from the table in the log (caught through the values file); a dump threshold in the log
that is not the floor. Logs of revision 1 are refused. A shard that ends with a non-zero exit code stops
`run_shards.sh` and is recorded with its code.

Further checks by the owner on the published run zip (`d4newlist_check.py` in `literature/d4-lists-code-logs.zip`):
every value recomputed from the partition by separate code, canonical forms and stabilisers of the representatives
by the brute-force `d4canon`, per-level table. Output formats: `literature/d4-lists.md` Section 6.
