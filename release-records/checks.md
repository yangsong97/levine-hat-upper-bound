# Checks run before the release

Release agent, 10 December 2026. Machine: 4 cores (Intel Xeon 2.60 GHz, AVX-512), 6.6 GB of memory, Ubuntu 24.04, g++ 13.3.0, Python 3.12, pdfTeX of TeX Live 2023. Times are the output of `date -u` on that machine. Every output below is copied from the run; nothing is typed in.

Order of the work: the tree was built from the project's folder; the checks 2 to 6 below were run on a fresh clone of it; then this file and `scan-report.md` were added to `release-records/`, the manifest was written again, and checks 1 and 2 were repeated on the final tree (their repetition is reported to the project, it cannot be printed inside a file that the manifest covers).

## 1. Only the listed replacements and omissions (`verify_release.py`, needs the project's folder)

```
$ python3 release-records/tools/verify_release.py FOLDER .
Fri Dec 11 02:02:29 UTC 2026
files of FILES.tsv compared: 858; members of paper-src.zip compared: 432; programs compared: 198
leaf members compared: 21073; without an identifier and identical: 20426; with replacements only: 647; replacements: 701; members left out as listed: 12
distinct identifiers: 163; distinct placeholders: 163
errors: 0
RESULT: ONLY THE LISTED REPLACEMENTS AND OMISSIONS
exit 0
Fri Dec 11 02:05:49 UTC 2026
```

## 2. Fresh clone; manifest; quoted hashes

```
Fri Dec 11 02:10:36 UTC 2026
$ git clone (local) into an empty directory; git status --short | wc -l
0
$ sha256sum -c MANIFEST.sha256 | grep -vc ': OK$'
0
$ sha256sum -c MANIFEST.sha256 | grep -c ': OK$'
1510
$ find . -path ./.git -prune -o -type f -print | grep -v '^./MANIFEST.sha256$' | wc -l
1510
$ python3 checks/check_quoted_hashes.py
equal     infile    675f941fca5d7456510847e1dfadd8c830a9ac3e8a2c3845db385ec26d4c684f  status/STATUS.md   (quoted in README.md)
equal     file      9ba9550ad48438d0836ddab3da480b3b69ffa0aac7b7878b5a0039e7ab429411  LICENSE-CC-BY-4.0   (quoted in README.md)
equal     file      ea6743ebb8495df939bfbc734a2951168d6b1512f408dba1217489657384570a  paper/hat-game-bound.pdf   (quoted in README.md)
equal     member    10f72917409d85c053cd266da128fd1f017432635dd2a02cfdee3dddb72d3a9c  artifacts/verification2/ladder-check-packet.zip::ladder-check-packet/treechk6.cpp   (quoted in REPRODUCING.md)
equal     stated    374f617f3049467e2fd76075a1f79c9fe1eb76b4921000877e161139348ed4f8  artifacts/structure/paper-appendixB-H4-reading.zip::h4-reading/README.txt   (quoted in REPRODUCING.md)
equal     member    44abee9af643d203dc3aca2d004d54f69f2d65e9cffd9936d8f4249c0512a9f2  artifacts/solvers/runs/runK_recorded_1107063.zip::exceptions5.txt   (quoted in REPRODUCING.md)
equal     xzmember  65ce017f105bf1d9c79680fa7dd8b00fbc06c30a673347cd448ec1b48b931140  artifacts/reductions/runK-dryrun.zip::runK-dryrun/logs/kinds_all.verdicts.xz   (quoted in REPRODUCING.md)
equal     stated    c898590e9d29c76a9350a16d580b18ada5211d6ae3ca64dbefba1f1d88ea7a8d  artifacts/reductions/runK-record-check.zip::runK-record-check/final_checks.log   (quoted in REPRODUCING.md)
equal     stated    d1a7110efbd447d4e4692b1427445aa7f6e875d3d8533e471db51d73c11d7339  artifacts/reductions/runK-record-check.zip::runK-record-check/final_checks.log   (quoted in REPRODUCING.md)
equal     file      e1d3e761d3c3c9f1c38753003fc8dc6294fcbfe74adf25368d976de4ac4eb439  artifacts/solvers/RUNBOOK-v7.3-K.md   (quoted in REPRODUCING.md)
equal     file      ea6743ebb8495df939bfbc734a2951168d6b1512f408dba1217489657384570a  paper/hat-game-bound.pdf   (quoted in REPRODUCING.md)
11 quoted hashes checked, 0 failures
QUOTED HASHES: ALL EQUAL
exit 0
```

## 3. Small checks (REPRODUCING.md, Part A)

```
Fri Dec 11 02:10:41 UTC 2026
$ bash checks/small_checks.sh /tmp/levine-small
=== STEP 1: the arithmetic of the bound (paper/src/checks/paper_numbers.py) ===
ALL OK
28
OK   tau_7/13440 = 1785064249/5079674880
STEP 1: PASS
=== STEP 2: the tree checker treechk6 and its self-test (verification2/ladder-check-packet.zip) ===
10f72917409d85c053cd266da128fd1f017432635dd2a02cfdee3dddb72d3a9c  treechk6.cpp
SELFTEST PASSED
STEP 2: PASS
=== STEP 3: the defect of the other tree checkers (caveat (xi)): a crafted certificate with a false statement ===
tree_check_p, crafted stream, tau 3100: exit 0 (0 = accepted; the statement is false, the exact value is 11680/3)
tree_check_p, control with W 1, tau 3100: exit 1
treechk6, crafted stream, tau 3100: exit 1
root closed: NO
treechk6, control with W 1, tau 4000: exit 0
root closed: YES
STEP 3: PASS
=== STEP 4: the record of run K (solvers/runs/runK_recorded_1107063.zip) and the bound read off it ===
44abee9af643d203dc3aca2d004d54f69f2d65e9cffd9936d8f4249c0512a9f2  exceptions5.txt
orbits: 1107063
kftest exit 0
# partitions 1107063; with the block sizes of F_1 or F_2 (all of G_5 searched for these): 2; kind F_1: 1; kind F_2: 1; malformed lines 0
65ce017f105bf1d9c79680fa7dd8b00fbc06c30a673347cd448ec1b48b931140  kinds_all.verdicts
d1a7110efbd447d4e4692b1427445aa7f6e875d3d8533e471db51d73c11d7339  kftest_K.log
record_bound_F exit 0
c898590e9d29c76a9350a16d580b18ada5211d6ae3ca64dbefba1f1d88ea7a8d  rbF.log
31:  with M_6 = 878759/186 (run I, listed): tau_7 = 446266445/94488 < 4722.995989, V_2 <= 89253289/253983744 < 0.3514134
32:  with M_6 = 14059025/2976 (L6-a): tau_7 = 57582731/12192 < 4722.993029, V_2 <= 57582731/163860480 < 0.3514132
33:  with M_6 = 14058613/2976 (L6-b): tau_7 = 1785064249/377952 < 4722.991939, V_2 <= 1785064249/5079674880 < 0.3514131
STEP 4: PASS
=== STEP 5: max H_4 = 57/160 by the structure agent's own search (structure/paper-appendixB-H4-reading.zip) ===
374f617f3049467e2fd76075a1f79c9fe1eb76b4921000877e161139348ed4f8  t3own.bin
search exit 0
largest N30 among the leaves: 11475615744, that is h = 448 N30 / 2^30 = 4788/1; leaves with this value: 832; leaves with h > 4860 - L: 0
output equal to the stored output of 19 November (without the line that depends on the order of the threads)
leaves_L72_top.txt identical
STEP 5: PASS
SMALL CHECKS: ALL PASS
exit 0
Fri Dec 11 02:14:05 UTC 2026
```

## 4. Every program compiles with its stated flags

```
$ python3 programs/build_all.py /tmp/levine-build
(lines "ok ..." not shown: 101)
Fri Dec 11 02:14:05 UTC 2026
$ python3 programs/build_all.py /tmp/levine-build
compiled 101 of 101, failed 0, 293 s, g++ 13.3.0
exit 0
Fri Dec 11 02:18:59 UTC 2026
```

## 5. The paper builds from its sources

```
Fri Dec 11 02:18:59 UTC 2026
$ pdflatex -interaction=nonstopmode main.tex   (three times)
pass 1 exit 0
pass 2 exit 0
pass 3 exit 0
Pages:           461
undefined references or citations in main.log: 0
Output written on main.pdf (461 pages, 3180266 bytes).
pdfTeX 3.141592653-2.6-1.40.25 (TeX Live 2023/Debian)
Fri Dec 11 02:19:17 UTC 2026
```

The PDF of the release has the number of pages that `pdfinfo paper/hat-game-bound.pdf` gives (463) (Tectonic 0.15.0, the build of the writer of the paper, an agent); pdflatex gives the number above. The Tectonic build was not repeated.

## 6. Scan

See `scan-report.md`.

## Not run

- The large runs (REPRODUCING.md, Part B): run K, run J, the 1,306 certificate trees, the lists of level 4, the searches for max H_5 and (MAX).
- `ketest` on every line of the record of run K (56 minutes on 4 cores by its stored log); the small checks use its stored verdicts, whose sha256 is checked.
- The self-tests and reruns of the other packages of `artifacts/`.
- Any program of the earlier repository.
- The Tectonic build of the paper.
