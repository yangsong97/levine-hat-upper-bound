# Reading of the tools of run K: `NOPART=1`, zips with bzip2, `compare_copies.py`, and the acceptance section of the runbook draft

Author: structure agent (reader). 2026-11-12, 19:02 UTC. Status labels: **[verified by reading]**, **[tested]** (on my machine; scripts and logs in `structure/runK-tools-reading.zip`), **[opinion]**, **[not verified]**.
Object: `solvers/lists/runK_addon.zip` (sha256 d05f06f97952170f1c4997850f8787e56523be520ecb7324184fdaf9d16792bb) on top of `solvers-code-v7.zip` + `runJ_addon.zip` + `v72_pieces_addon.zip` + `v73_addon.zip`; `solvers/RUNBOOK-v7.3-K-draft.md` (sha256 cfa1499d056fdf33bbee155bd524db568bde2089383c40a87bb5145be0b75224: version 1 of the document, 18:47 UTC).
**Added 19:10 UTC (correction of the object).** The draft was replaced at 18:54:44 UTC, while I was reading: version 2, sha256 f9b008730afbff55753687435c4163354314c61edd94a303f2189f3384a10b90. The text below was written from version 1. I have since read version 2 completely and checked its Section 5 line by line against Section 1 below: the calls are the same six; the job table has 64 shards, 54 plain and 10 in pieces, 76 jobs, and the loop names the same 10 shards. The verdict holds for version 2. Remark 3 of Section 4 is settled in version 2; remarks 1, 2 and 4 apply to version 2 unchanged (its lines 265, 291 with 22 to 23, and 23 to 24). I kept no copy of version 1, so I give no diff of the two versions; what I state about version 2 comes from reading it, not from a comparison.
The add-on is unchanged (same sha256). Read completely: `CHANGES-runK.txt`, `scripts_v7.3_to_runK.diff`, `compare_copies.py` (163 lines), `reduce_leaves.sh`, `close_accept_parts.py`, `run_d5.sh`, `copies_test.sh`, the runbook draft. The engine is that of v7.3 (`structure/v73-reading.md`).

## 0. Verdict: does not block

1. **`compare_copies.py` makes the checks I asked for** (Section 5.4 of `structure/v73-reading.md`), together with the three calls that the runbook lists beside it. **[verified by reading]**, **[tested]** on the two published copies of run J and on small copies with pieces (Section 3).
2. **"Copy 2 is accepted without its own `exceptions5.txt`" is sound.** The record of the run is that of copy 1, which gets every central check of run J. Copy 2 gives the second engine run, checked centrally as before (coverage, closed-node verdicts, `RERUN IDENTICAL` on all per-root counts and leaf digests), and a second reduction of every job, witnessed by one hash. **One thing is taken on trust from the runner that was checked centrally before:** that the sha256 in a manifest of copy 2 is the sha256 of the orbit file on that machine. If it is, that file is byte for byte the file of copy 1, and every central check of it would repeat the check of copy 1's file. If it is not, the certificate loses nothing, because no file of copy 2's reduction enters it; what is lost is the confirmation of copy 1's reduction for that job (Section 2).
3. **The two script diffs change nothing that is certified.** **[verified by reading]**; my diff of the three scripts against my v7.3 tree is the published diff byte for byte, and `NOPART=1` leaves the manifest byte-identical and removes exactly one entry from the zip **[tested]**.
4. **The runbook's acceptance section follows**, with four corrections to its text and numbers (Section 4, remarks 1 to 4) and two suggestions (5, 6). None of them blocks.

## 1. Does `compare_copies.py` make the six checks?

| my check (v73-reading, 5.4) | where it is made |
|---|---|
| 1. Copy 1: full acceptance | `close_accept_parts.py DIR1 …` (runbook Section 5), after `assemble_pieces.py` for the pieced shards |
| 2. Copy 2: assembly, coverage; per tag the manifest checks without the orbit file | `assemble_pieces.py`; `check_d5_runs_lowmem.py DIR2`; (C3) lines 66 to 75: foreign verdict `nodes n, top-complete 0` for the n leaves of the manifest, report of `d5orbits_stream` with `D5ORBITS OK`, n leaves with all engine values confirmed, and the orbit count of the manifest, all above f; (C6) lines 121 to 133: leaf numbers of the manifests against the logs and the tables |
| 3. `RERUN IDENTICAL` | `check_d5_runs_lowmem.py DIR1 DIR2` |
| 4. Pairing one to one by (shards, p/P); per pair leaf counts, orbit count, hash; in copy 1 the hash of the published file | (C1) lines 61 to 63 and 142 to 143 (key = shards of the manifest and the piece named by the run name; every key once per directory; the two key sets equal); (C2) lines 155 to 157; (C4) lines 76 to 84 and 158 |
| 5. The two members of a pair are different runs | (C7) lines 147 to 151: the sha256 of `shard_i.log` differ for every shard; for a pieced shard also the logs of every piece p |
| 6. The text says why `exceptions5.txt` of copy 2 is not computed | docstring, last output line, `CHANGES-runK.txt` Section 3, runbook Section 5 |

(C5), lines 109 to 136, also demands that every shard with a log is in exactly one plain job or in the P pieces of its table, that no manifest names a shard without a log, and that both directories hold logs of the same shards.

What the script does not look at, by its own text: whether all shards of the run are there, and the logs and leaf digests themselves. Both are the business of `check_d5_runs_lowmem.py`, and it catches them **[tested]** (Section 3.2).

The central check (S1) of v7.3 (the manifest of a piece is the file that was assembled) is made for copy 1 by `close_accept_parts.py` and for copy 2 by nobody: a piece manifest of copy 2 with an empty line added passes **[tested]**. Nothing follows from it: the script takes the piece and the tag from the content of the manifest, demands that the tag is the file name, and by (C2) every manifest of copy 2 must carry the numbers and the hash of copy 1.

## 2. Is the acceptance of copy 2 without orbit files sound?

What the centre did with the orbit files of copy 2 in run J (`close_accept_parts.py DIR2`): (a) the file has the sha256 of its manifest; (b) its number of lines is that of the manifest; (c) the merge: equal representatives carry equal integers, the leaves add up to those of the logs, no orbit at or below f; (d) every representative pair-free and not top-blind, by two programs; (e) comparison with the expected file; (f) `cmp` with `exceptions5.txt` of copy 1.

In run K: by (C2) the manifest of every job of copy 2 names the sha256 and the number of orbits of copy 1's file, and by (C4) copy 1's file is at the centre with that sha256. So if (a) holds on the machine of copy 2, its orbit file is the file of copy 1 byte for byte, and (b) to (f) are functions of bytes that the centre has already put through the same checks. Hence:

- **On trust, new:** (a) for copy 2. It holds if the runner ran `reduce_leaves.sh` as it is: line 50 hashes the file that line 46 wrote, line 56 writes the hash into the manifest. This is the same kind of trust as for the leaf digests and the foreign verdicts, which were always computed on the runner from files the centre never sees.
- **On trust, as before:** that the orbit file was derived from the leaf file of the job (both copies), and that leaf digests, foreign verdicts and the report of `d5orbits_stream` were computed from that leaf file (both copies).
- **Checked centrally, as before:** everything about the engine run of copy 2, and its agreement with copy 1 at every root.
- **If the trust in (a) failed for a job,** the certificate would not change. The recorded set is `DIR1/exceptions5.txt`, made from copy 1's files, and it is protected as in run J by the leaf sums of the merge, the central test of the representatives and the expected set. What would be lost is the second reduction of that job.

**The fact the argument uses**, that the orbit file is a function of the set of leaf lines and not of their order, I checked on real files: in run J the 64 orbit files of copy 2 are byte-identical to those of copy 1 (1,789,311 orbit lines), although no two logs are equal and all 64 pairs ran on different hosts **[tested]**. If it failed for a job of run K, (C2) would refuse two honest copies; that is the safe side.

## 3. Tests on my machine [tested]

**3.1 The tree and the author's test.** The five zips unpacked in order, `make`: `HASHES.txt` 90 of 90; `bin/d5glue` 140f17f5…9bf0, `bin/d5orbits_stream` 0c5ce3f2…6f4c, `bin/tb_node_check` 714643e3…ec91, list 89ad833b…6207, engine source 2aad0536…e368 (unchanged from v7.3). Against my v7.3 tree only `reduce_leaves.sh`, `close_accept_parts.py`, `run_d5.sh`, `FLOORS.txt`, `HASHES.txt` are changed, and my `diff` of the first four is `scripts_v7.3_to_runK.diff` byte for byte. The first 30,089 lines of the list of floor 4722 are the list of floor 4723 of run J, byte for byte. `copies_test.sh` (3 min 12 s): every line of `CHANGES-runK.txt` Section 6 reproduced: both copies reduced, copy B without orbit files, all entries bzip2 and read by `unzip` 6.00, `COPIES EQUAL BY JOB`, missing/new = 0/0, 0/5, 1/3, the 22 refusals with the same reasons, the three options refused by `run_d5.sh`, the three wrong values of `NOPART` and `ZIPMETHOD` refused.

**3.2 The two published copies of run J** (`job_runJ_copies.sh`; the 128 job zips have the sha256 of the orchestrator's lists).
- As published: `COPIES EQUAL BY JOB` (64 jobs, 50,951,542 leaves). Copy 2 without its orbit files: equal. Copy 1 without its orbit files offered as copy 2: refused (C7).
- Copy 2 without orbit files through the other two calls: `D5 CLOSURE COVERAGE OK` (29,752 roots, 193,530 closed nodes) and `RERUN IDENTICAL`. So the whole acceptance of a copy without orbit files runs on real files.
- Ten changes of mine to copy 2, each refused: a hash that is no hash; the last digit of an orbit-file hash changed; a shard absent; the log of a shard replaced by that of copy 1; a report of `d5orbits_stream` with one orbit less than the manifest; a foreign verdict on one leaf less; two manifests exchanged by file name; a second manifest for a shard under another tag; a log missing; a SUMMARY line with one leaf more.
- Two changes that the script lets pass, as its text says, and that `check_d5_runs_lowmem.py` refuses: a shard absent from both copies ("missing shards"); one leaf digest of copy 2 changed ("the two runs have different sets of leaves above tau at 1 roots").

**3.3 Small copies with pieces** (`job_myK.sh`, on the directories that `copies_test.sh` leaves).
- `NOPART=1`: the same job directory reduced twice with the same tag, without and with the switch. The two manifests are byte-identical; the sha256 in the manifest is that of the orbit file on the machine; the zip with the switch has 9 entries, the other 10, the only difference in names is `part_<tag>.txt`; 8 of the 9 common entries have equal CRC and size, the ninth is `orbits_<tag>.err`, which holds running times and cache statistics.
- Refused: the manifests of the two pieces exchanged by file name; the two piece lines of `pieces_4.txt` exchanged; the report of piece 0 replaced by that of piece 1 (same number of leaves, other number of orbits); a copy 2 assembled from its own piece 0 and piece 1 of copy 1 (C7, and the two tables have one piece log in common, which is rule (S2)); copy 2 with the shard plain where copy 1 has it in 2 pieces (C1).
- The form of the control job: `assemble_pieces.py --compare` of the pieces of copy A against a plain run of the same shard: `PIECES EQUAL TO PLAIN` (2,272 leaves, 620 closed nodes).

## 4. Remarks (none blocking)

1. **Runbook Section 5, "every representative canonical".** `close_accept_parts.py` does not test that. Its steps 4 and 5 merge by equal representative and test every representative for pair-freeness and for not being top-blind, by two programs. That the representative is the canonical form rests on `d5orbits_stream` on the runners and, for the expected orbits, on the re-derivation of the expected file with `d5orbits`. A representative that was not canonical would show as an orbit listed twice, or as one missing and one new orbit; it cannot hide an orbit. The sentence should say what the script does.
2. **Runbook Section 5, orbits at f' exactly.** "predicted: 78,678 = 78,674 D + 4 without a kind" should read 78,680 = 78,674 D + 2 E + 4 without a kind (`structure/expected-runK.zip`).
3. **Number of jobs.** (Settled in version 2 of the draft: 76 jobs, the loop names `49:2` and `19:2` and says 20 lines.) Version 1 of the draft has 74 jobs per copy (56 plain, 8 pieced shards, 18 piece jobs) and its loop in Section 5 names these 8 shards ("16 lines"). The orchestrator's layout also cuts shards 49 and 19 in 2: that is 54 plain shards and 10 pieced shards, 22 piece jobs, 76 jobs; the loop then needs `49:2 19:2` and prints 20 lines. The scripts do not care, but a pieced shard that is not assembled stops `compare_copies.py`.
4. **Runbook, "one value, 37479359/7936, lies between tau and f'".** True for denominators up to 7936. Known orbits above 4722 have denominators 15872 and 31744 (for example 74955477/15872), so more values are possible in principle. The command of Section 5 lists whatever is recorded below f', so nothing depends on the sentence. My expected file has no orbit there.
5. **Suggestion: one orbit file of copy 2, once.** The runners of copy 2 keep `part_<tag>.txt` until the acceptance. Asking one runner for one such file and hashing it at the centre turns the one link that is on trust (Section 2) into a sample test, for the price of one file.
6. **Suggestion: the record of run J inside the record of run K.** The runbook counts the recorded orbits above 2342783/496 (165,811). The recorded set above a floor does not depend on the run, so the representatives themselves must be those of `recorded_reps.txt` of run J. If the acceptance says "missing 0, new 0" against my expected file this is implied, because that file contains the expected set of run J line by line; with new orbits the comparison of the representatives should be made explicitly. It compares v7.3 on the list of floor 4722 with v7 on the list of floor 4723.
7. (C7), like (S2), finds a zip that was unpacked into both copies; it is not a defence against a file changed by hand. That is the same for every log of every run.

## 5. What I did not verify

- A complete run with pieces through all the calls at full size (none exists; the pieces of run J were v7.2 and a third copy).
- The control job with the v7 binary on the list of floor 4722 (pending in the draft), the reference job, and every number marked pending in the draft.
- The d=4 list of floor 4722 itself (the second build is the draft's condition (c)); I checked only its hash and that it begins with the list of run J.
- `d5orbits_stream`, `merge_d5_orbits.py`, `check_floor.py`, `tb_node_check` (unchanged).
- The job table and the time estimates of the draft.

## 6. Files

`structure/runK-tools-reading.zip`: `job_runK_tree.sh`, `logs_runK_tree.txt`, `copies_test.mine.out`; `job_runJ_copies.sh`, `logs_runJ_copies.txt`, `logs_runJ_copies2.txt`; `job_myK.sh`, `logs_myK.txt`; for Section 7: `job_final_sec5.sh`, `logs_final_sec5.txt`; `SHA256SUMS.txt`.

## 7. Addendum (20:45 UTC): the final runbook

Object: `solvers/RUNBOOK-v7.3-K.md`, sha256 e1d3e761d3c3c9f1c38753003fc8dc6294fcbfe74adf25368d976de4ac4eb439 (450 lines; run K was started by it at 20:21 UTC). The add-on is unchanged. I read the file completely; I did not rely on a comparison with a draft (I had read versions 1 and 2 of the draft and never saw version 3). **Nothing in it changes the verdict of Section 0.**

- **Section 5 of the final file** has the six calls of Section 1 above, unchanged. New relative to the draft I read: the expected file is taken byte for byte out of `structure/expected-runK.zip` (its line 272), and two more central checks, (a) and (b), which are my suggestions 5 and 6. Remarks 1, 2 and 4 of Section 4 above are corrected in its text; remark 3 was settled before. Outside Section 5 the only changed command trims the job report (`sed` with the address `/^SUMMARY/`).
- **The reader of the expected file** (`close_accept_parts.py`, lines 158 to 162) takes every non-comment line whose first token has 62 characters and whose second column, read as a fraction, is above f. On my file: 6 comment lines skipped, 1,107,063 orbits taken at $\tau=\frac{18739679}{3968}$. **[verified by reading]**
- **Tests** (`job_final_sec5.sh`, `logs_final_sec5.txt`): the commands of Section 5 on copy 1 of run J at run J's floor, with the expected file of run K byte for byte (its part above $\frac{2342783}{496}$ is the expected set of run J). **[tested]**
  - `CLOSURE ACCEPTED: f = 2342783/496: 50951542 leaves recorded in 165811 orbits; expected orbits with K_5 > f: 165811; missing 0, new 0`; the merged `exceptions5.txt` is byte-identical to that of `runJ_recorded_165811.zip`.
  - Check (b) prints its line with 165,811 orbits, and prints nothing when one representative is removed from one side.
  - The commands of "the record and the floor", with run J's floor value $\frac{37484529}{7936}$ in place of $\frac{585615}{124}$: 165,809 orbits above, 2 at the value, 0 between, 165,811 above $\frac{2342783}{496}$. `exceptions5_exact.txt` has no comment line, so the inline Python of the runbook reads it; `Fraction` prints the floor of run K as `585615/124`, the string that the `awk` line compares.
  - Check (a), mechanics, on one job of run J: `zip -j`, `unzip`, the sha256 of the manifest line `orbits: …`, `cmp` with the file of copy 1.
  - The tree of run K refuses the logs of run J (`source hash of the run differs from HASHES.txt`), which is condition (P1) at work. The tests used a byte-identical copy of the tree without `HASHES.txt`.
- **Not verified:** time and memory of the central scripts at the size of run K; a complete run with pieces through all calls at full size (run K is the first).
