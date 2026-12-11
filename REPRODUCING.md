# Reproducing the checks

All commands are run from the root of this repository. Paths under `artifacts/` are those of the paper's Appendix J, which has, claim by claim, the programs, files, command lines, machines and times; this file is a guide to it, with the commands that were run again for this release.

Machine used for this release: 4 cores (Intel Xeon, 2.60 GHz, with AVX-512), 6.6 GB of memory, Ubuntu 24.04, g++ 13.3.0, Python 3.12. Times below are wall-clock times on that machine unless they are marked "from the paper".

## Part 0: integrity (1 minute)

```
sha256sum -c MANIFEST.sha256 | grep -vc ': OK$'        # expected: 0
sha256sum -c MANIFEST.sha256 | grep -c ': OK$'         # expected: 1512
python3 checks/check_quoted_hashes.py                  # expected last line: QUOTED HASHES: ALL EQUAL
```

`MANIFEST.sha256` lists every file of the tree except itself. Paper: `paper/hat-game-bound.pdf`, stage 11, 463 pages, sha256 `ea6743ebb8495df939bfbc734a2951168d6b1512f408dba1217489657384570a`.

## Part A: small checks (minutes, on a laptop)

```
bash checks/small_checks.sh /tmp/levine-small          # about 4 minutes; 2 GB of disk; expected last line: SMALL CHECKS: ALL PASS
```

Its five steps, each printing `STEP n: PASS`:

| Step | What | Expected output | Time |
|---|---|---|---|
| 1 | The arithmetic of the bound in exact fractions: `python3 paper/src/checks/paper_numbers.py` | 28 lines `OK`, among them `tau_7/13440 = 1785064249/5079674880` and `1785064249/5079674880 < 0.3514131`; last line `ALL OK`; output identical to `paper/src/checks/paper_numbers.log` | 1 s |
| 2 | The tree checker `treechk6` (Verifier 2), built by `build.sh` of `artifacts/verification2/ladder-check-packet.zip` (`g++ -O2 -fopenmp -o treechk6 treechk6.cpp`), and its self-test on nine sample streams | `treechk6.cpp` sha256 `10f72917409d85c053cd266da128fd1f017432635dd2a02cfdee3dddb72d3a9c`; `SELFTEST PASSED` | 15 s |
| 3 | The defect of caveat 9: a crafted certificate (`paper/src/checks/W-defect/bigW_stream.txt`) with a false statement | `tree_check_p` exits 0 and prints `STATEMENT: 13440 H_6(P) <= 3100 ...` (false: the exact value is 11680/3); `treechk6` prints `root closed: NO`; with the control stream (`W 1`) at 4000 it prints `root closed: YES` | 5 s |
| 4 | The record of run K and the bound read off it: `exceptions5.txt` from `artifacts/solvers/runs/runK_recorded_1107063.zip`; `kftest`, `komega_list`, `record_bound_F.py` of `artifacts/reductions/runK-dryrun.zip` (every value of every line recomputed exactly; kinds from the stored verdicts of `ketest`) | `exceptions5.txt` sha256 `44abee9af643d203dc3aca2d004d54f69f2d65e9cffd9936d8f4249c0512a9f2`, 1,107,063 orbits; `kind F_1: 1; kind F_2: 1`; `kinds_all.verdicts` sha256 `65ce017f105bf1d9c79680fa7dd8b00fbc06c30a673347cd448ec1b48b931140`; `kftest_K.log` sha256 `d1a7110efbd447d4e4692b1427445aa7f6e875d3d8533e471db51d73c11d7339`; `rbF.log` sha256 `c898590e9d29c76a9350a16d580b18ada5211d6ae3ca64dbefba1f1d88ea7a8d` (the value in the stored `final_checks.log` of `artifacts/reductions/runK-record-check.zip`), with the line `... tau_7 = 1785064249/377952 < 4722.991939, V_2 <= 1785064249/5079674880 < 0.3514131` | 1 min |
| 5 | $\max H_4 = 57/160$ by the structure agent's own search: `h4own table`, `h4own search t3own.bin 72` (`artifacts/structure/paper-appendixB-H4-reading.zip`; build `g++ -O2 -march=native -fopenmp -std=c++17 -o h4own h4own.cpp`) | table file sha256 `374f617f3049467e2fd76075a1f79c9fe1eb76b4921000877e161139348ed4f8` (763,597,288 bytes, deleted at the end); `largest N30 among the leaves: 11475615744, that is h = 448 N30 / 2^30 = 4788/1; leaves with this value: 832; leaves with h > 4860 - L: 0` ($4788/13440 = 57/160$); output equal to the stored output except one line that depends on the order of the threads; `leaves_L72_top.txt` identical | 2 min |

Not run in step 4: `ketest` on every line of the record (56 minutes on 4 cores by its stored log). Command: `bash runK-dryrun/src/run_dryrun.sh` in a directory with the record, see the README of that archive; its verdict file must have the sha256 of step 4.

### Compiling every program (5 minutes)

```
python3 programs/build_all.py /tmp/levine-build        # expected last line: compiled 101 of 101, failed 0, ...
```

`programs/BUILD.tsv` gives the flags of each of the 101 C++ programs that Appendix J names and says where they come from. For 33 programs no build line was found in their package; they are compiled with `-O2 -std=c++17 -march=native -fopenmp -pthread`, a choice of this release (marked `RELEASE DEFAULT`). Two lines were corrected by this release, as the table says: one include path, and one stated line that does not link without `-fopenmp`. The level-5 engines (`d5glue`, `hsearch`, `typeB`) need a processor with AVX-512.

### Building the paper (1 minute)

```
cd paper/src && pdflatex -interaction=nonstopmode main.tex && pdflatex -interaction=nonstopmode main.tex && pdflatex -interaction=nonstopmode main.tex
```

Expected: `main.pdf` with 461 pages and no undefined reference (TeX Live 2023 of Ubuntu 24.04: packages `texlive-latex-recommended texlive-latex-extra texlive-fonts-recommended texlive-science`). The PDF of this repository was built by the writer of the paper (the reductions agent) with Tectonic 0.15.0 (`tectonic --keep-logs main.tex`, XeTeX engine) and has 463 pages; the two engines break lines differently, so the files are not byte-identical. The Tectonic build was not repeated for this release.

## Part B: the large runs (not repeated for this release)

All numbers of this part are taken from the paper (Section 10 and Appendix J) and from the run books; none was measured again. A "machine" is a 4-core machine with AVX-512 and 8 GB of memory; a machine-hour is one hour of one such machine. The paper's sum for all computations is about 224.6 machine-hours.

| Run | What it establishes | How to run it | Cost (from the paper) | What is kept here |
|---|---|---|---|---|
| **Run K** (level 5) | the certificate behind step 3 of the argument: 30,090 roots, 352,761,625 leaves, 199,743 closed nodes, 1,107,063 recorded orbits | `artifacts/solvers/RUNBOOK-v7.3-K.md` (sha256 `e1d3e761d3c3c9f1c38753003fc8dc6294fcbfe74adf25368d976de4ac4eb439`): Section 1 set-up (`solvers-code-v7.zip`, then the add-ons `runJ_addon.zip`, `v72_pieces_addon.zip`, `v73_addon.zip`, `runK_addon.zip` of `artifacts/solvers/lists/`, then `make`); Sections 2 and 3 the 76 jobs; Section 5 the central acceptance. Command of one job, as its log records it: `./bin/d5glue data/d4_lit_f4722_pairfree.txt 18739679 3968 4722 1 OUT shard=S/64 pen=32 directf=8 gamma=589/2 listmode topclose closednodes tasktimes [piece=p/P]` | **76 jobs, each run twice on different machines: 152 machines**; 119.51 machine-hours with the control job (about 47 minutes per job on average) | the 153 job archives (logs, digests, manifests, closed-node checks), the record, the acceptance outputs. Not kept: the leaf files (they stayed on the machines of the jobs) |
| **The 1,306 certificate trees** (level 6) | step 4 of the argument | generator and first checker: `artifacts/designs/tests/ladder-runner-packet.zip`; second checker: `artifacts/verification2/ladder-check-packet.zip`. `unzip ladder-runner-packet.zip && unzip ladder-check-packet.zip -d ladder-runner-packet && cd ladder-runner-packet && bash setup.sh`, then one of the 24 parts of `parts.txt` with `run_part.sh` (README of the packet) | 24 machines, 7 to 15 minutes per part; 4.81 machine-hours; one machine: about 4 hours (estimate of the agent that made the packet); Verifier 2's own complete computation: 2 h 41 min on one machine | the record of every tree (root, threshold, numbers of nodes and leaves, largest leaf bound, **byte count and sha256 of the certificate stream**). **Not kept: the certificate streams, 212,122,343,009 bytes (212 GB)**. They were read by the checkers while they were written and are produced again by the generator; a rerun is compared with the record by byte count and sha256 |
| Run J (level 5, the earlier floor) | $M_6$ of step 4 | `artifacts/solvers/RUNBOOK-v7-J.md` | two copies of 64 shards (128 job archives); 90.25 machine-hours | the 128 job archives and the record |
| Lists of level 4 | the roots of the level-5 runs | two separately written builders: `d4search` (`artifacts/solvers/solvers-code.zip`) and `d4list` (`artifacts/literature/d4list-shard-kit-v2.zip`); commands in Appendix J | 4.50 machine-hours | the lists, the shard logs, the comparisons |
| $\max H_5 \le 17/48$ and (MAX) | inputs | Appendix J | 4.02 and 1.48 machine-hours; second engine 143.3 processor-hours | logs and lists |

What a rerun can and cannot show is in the paper's Section 10: the hashes of the binaries are on record for some programs only; the outputs that stayed on the machines of the jobs can only be produced again.

## What was run for this release, and what was not

Run on the machine above, on a fresh clone of this tree: Part 0, Part A (all five steps), the compilation of all programs, the pdflatex build of the paper. The outputs are in `release-records/checks.md`.

Not run: everything of Part B; `ketest` on the full record; the Tectonic build of the paper; the self-tests of the other packages; any program of the earlier repository.
