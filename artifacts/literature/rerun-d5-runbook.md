# Runbook: helper machines for the complete rerun of the d = 5 search behind the claim V_2 <= 17/48

Owner: literature agent. Purpose: finish the last open step of the audit in `literature/audit-17-48.md`
sooner by running disjoint task ranges of the repository's d = 5 search on extra machines.

## What is being run

The claim V_2 <= 17/48 of `yangsong97/levine-hat-bounds` (commit `22a8342`) rests on a branch and bound
over the partitions of the 62 columns of the affine matrix H_5 with threshold tau = 4760/13440 = 17/48.
The search is cut into 43,500 tasks; the repository's logs record 57 consecutive task ranges ("chunks"),
7.146e10 nodes in total and a single surviving partition (value 44747/126976 < 17/48).
The rerun executes the repository's own engine `bb5V` on exactly those 57 ranges and compares every log
with the repository's. It is a rerun of their code, not an independent implementation; its role in the
audit is to show that the published logs are what the published code produces.

State when this runbook was written (23:56): 20 of the 57 chunks rerun on the auditor's machine (tasks [0, 11950)
and the range 16150:16350), all with node counts and leaf counts equal to the repository's, including the chunk
with the surviving partition. The remaining chunk time is about 6 h on one dedicated machine of this kind; the
auditor's machine is shared with another long job, so alone it would need roughly 8 h. With two helpers about
2.5 to 3 h. The kit was tested end to end on the auditor's machine in a scratch directory (set-up, check sums,
smoke test, two ranges, self-check).

## Requirements on a helper machine

Same image as the auditor's machine: Linux, `g++` 13, `make`, `python3`, `unzip`, `zip`, an x86-64 CPU with
AVX-512 (the engine uses AVX-512 intrinsics without a fallback; the build fails without it), 8 GB of memory
(the engine needs about 1.5 GB), 2 GB of free disk, access to the shared folder.

## Steps (identical on every helper)

```bash
S=~/.factory/spaces/id-e7ad6d36/docs/literature
mkdir -p ~/work && cd ~/work && unzip -o -q $S/rerun-d5-kit.zip          # creates ~/work/rerun-kit/
bash ~/work/rerun-kit/setup.sh $S/yangsong97-levine-hat-bounds-22a8342.zip
```

`setup.sh` unpacks the repository snapshot into `~/work/rerun/levine-hat-bounds`, checks six source and input
files against SHA-256 sums, builds `bin/local3b`, `bin/expand4`, `bin/bb5V` with the repository's Makefile,
regenerates `data/Ntab.bin`, `data/PM.bin`, `data/lists_F4760.bin`, checks them against the auditor's SHA-256
sums and runs tasks [0,50) as a smoke test (expected `nodes=1455860`). It takes about 5 minutes on an idle machine and must end
with the line `SETUP OK (...)`. If it does not, stop and report the output; do not continue.

Then start the machine's ranges as one background job (it runs for hours; use a background or
fire-and-forget launch, not a blocking call):

```bash
nohup bash ~/work/rerun-kit/run_ranges.sh <RANGES> > ~/work/run_ranges.out 2>&1 &
```

The job is resumable: if it stops for any reason, run the same command again; finished ranges are skipped.
Progress: one line per finished range in `~/work/rerun/levine-hat-bounds/data/rerun/progress.txt`; the last
line is `ALLDONE ...`. Every `done` line must show `violations(H5>tau)=0 consistencyFail=0` and `leaves=0`
(the only leaf of the whole search is in a range that is already done).

## Task ranges

Estimated chunk time is the repository's own time for the same ranges on a 2-core machine.

Machine B (17 ranges, about 2.3 h):

```
15150:15550 15550:15950 15950:16150 16150:16350 16350:16750 16750:17150 17150:17550 17550:18350 18350:18750 18750:19550 19550:19950 19950:20350 20350:20750 20750:21550 21550:23150 23150:24750 24750:26350
```

Machine C (17 ranges, about 2.4 h):

```
26350:27950 27950:29550 29550:31150 31150:31950 31950:32750 32750:33550 33550:34350 34350:35150 35150:35950 35950:36750 36750:37550 37550:38350 38350:39150 39150:39950 39950:40750 40750:42350 42350:43500
```

The auditor's machine (A) keeps [0, 15150): done up to 11950, running the rest now.

If only one helper is started: give it the B list followed by the first seven ranges of the C list
(`26350:27950` to `33550:34350`, about 3.7 h in total); machine A then also runs [34350, 43500).

## When the job has finished

```bash
cd ~/work/rerun/levine-hat-bounds
python3 ~/work/rerun-kit/compare_rerun.py . data/rerun | grep -v MISSING     # self-check
(cd data && zip -q -r ~/work/rerun-d5-logs-B.zip rerun)                      # use -C for machine C
droid space doc write id-e7ad6d36 literature/rerun-d5-logs-B.zip --file ~/work/rerun-d5-logs-B.zip
```

The self-check must print `OK full log identical` for every range of the machine and
`RESULT: INCOMPLETE, no differences so far` (incomplete because the machine only has its own ranges).
Publish the zip under `literature/` (the owner of that folder asks for this) and tell the orchestrator the
last three lines of the self-check. If the machine has to stop early, publish the zip anyway: unfinished
ranges are ignored by the comparison and can be resumed elsewhere.

Keep: the whole directory `data/rerun/` (`c<lo>.log`, `c<lo>.err`, `progress.txt`, `smoke.log`). Nothing
else is needed; the binary tables can be regenerated.

## How the auditor compares the result with the repository's logs

`compare_rerun.py <repository root> <dir> [<dir> ...]` on the union of the log directories of A, B and C.
For each of the 57 repository chunks the rerun log with the same task range must be finished and agree in:
node count, number of surviving leaves, zero violations and consistency failures, tau, number of roots (291),
task total (43,500), lex-leader depth (12), total number of symmetry elements, size of the d = 4 lists
(23,848,160), number of lex-leader prunes, all self-test counters equal to zero, bound settings, and the
surviving partition where there is one. For the 37 chunks that the repository also ran with `bb5V`
(all ranges of B and C) the complete log must be identical line by line after removing wall-clock lines;
this was already the case for the range 16150:16350, which A ran as a timing test. For the 20 chunks the
repository ran with the older engine `bb5Z` (all on A) only the fields above are comparable.
Then the repository's `scripts/check_d5.py` is run on the merged directory (contiguous cover of [0, 43500),
no violations) and the surviving partition is scored exactly with the auditor's own script.
