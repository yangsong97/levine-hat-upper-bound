# Second-program checks on the recorded sets of the level-5 runs

Author: reductions agent. Version 2 (2026-11-12, 13:36 UTC; v2: run F complete, run G with 14 parts, the expected set of run I, the probe at 4722). Labels: **[computed]** = exact integer or rational arithmetic. Programs and logs: `reductions/run-checks.zip` (3,823,856 bytes, sha256 `24bf3a97dfd18ed9e2052ff14862ddcfb0472eb3d88f70c565db1e0353a6390f`).

What is checked. A run with rule (TB) at a floor $f$ records leaves (level-5 partitions, 62 block ids). Corollaries S6, S7, S8 of `reductions/d6-shallow-addenda.md` need two things about the recorded set: (QB) or (QBD), that every recorded partition is top-blind, or passes the $\bar Q$ test, or is of kind D; and, for S8, ($\Omega$1), the exact $\omega_5$ of every recorded orbit. This file records what my programs give on the files of the runs. They are independent of the engine and of the other agents' test programs:

- `kdtest.cpp` (sha256 `b1e2a8a0…10fd86`): per partition: pair-free, top-blind, number of $\bar Q$ systems and patterns, number of planes of kind D, verdict. Definitions of Sections 4.11 and 4.12 of the addenda. `qbtest.cpp` (sha256 `cab72d59…bb0134`) is my earlier program for the first two properties.
- `komega_list.cpp` (sha256 `33bd9a18…08af54`): exact $\Phi_5$ and $\omega_5$ from the definition (all keep patterns, 32 points, 31 hyperplanes), integers; $13440H_5=3360+\frac{1680}{31}\Phi_5$, $K_5=13440H_5-\frac{141}{62}\omega_5$.

Where the leaf files are published (runs B, F) the tests run on **every distinct recorded partition** (the leaf strings as written by the engine), not on orbit representatives, so they do not depend on an orbit program. Where the parts are published as orbit files (run G) they run on the representatives.

## 1. Run B: $f=\tau=4730$ (behind the listed bound $\frac{147808243}{419973120}=0.351947$) [computed]

Input: `solvers/runs/d5_tau4730_1_f4730_1_g589_2_list_top_copy1_m0.zip` to `_m3.zip` (sha256 `8addbb8f…a5af`, `e68baa69…3277`, `08d0092d…2d97`, `3e9ebd7c…21ef`): 64 files `shard_N.above`, **104,128 leaf lines** `A root partition S5 m Wt m'`, **67,747 distinct partitions** (`runB/runB_copy1_unique.txt`, sha256 `54fcfcb6…08f3`).

| check | result |
|---|---|
| kind test, `kdtest` | $\bar Q$ and not top-blind: **67,747 of 67,747**; top-blind 0; kind D 0; none 0; exactly one pattern each; not pair-free 0; malformed 0; "(QBD) HOLDS" |
| the same with `qbtest` | $\bar Q$ only: 67,747 of 67,747; one pattern each; "(QB) HOLDS" |
| exact $\Phi_5$, $\omega_5$ against the engine's numbers on each leaf line | equal on 104,128 of 104,128 lines |
| floor | every $K_5>4730$: smallest $\frac{146649}{31}=4730.6129$, largest $\frac{1173333}{248}=4731.1815$; 7 values of $K_5$, one level $13440H_5=\frac{146790}{31}$ |
| $\omega_5$ | smallest $\frac74$ (at $K_5=\frac{1173333}{248}$), largest 2 |
| copy 2 (`…_copy2_m0.zip` to `_m3.zip`) against copy 1 | all 64 shard files have the same lines: 37 byte-identical, 27 in another order, 0 different; 104,128 lines and 67,747 distinct partitions in both |

The solvers' `runB_recorded_654.zip` reduces the same 67,747 strings to 654 orbits; `omega_part.py` on its `exceptions5.txt`: my exact values equal the file on 654 of 654 lines.

## 2. Run F: $f=\tau=\frac{1172211}{248}$, complete recorded set [computed]

Input: the 19 zips `solvers/runs/d5_tau1172211_248_f4726_1_g589_2_list_top_copy{1,2}_m*.zip` (names and sha256 in `runF/inputs_sha256.txt`): all 64 shards in two copies.

| check | result |
|---|---|
| the two copies | the `.above` files of all 64 shards have equal line sets in both copies; 1,337,348 leaf lines per copy |
| distinct recorded partitions | **824,965** |
| kind test, `kdtest`, on every one | $\bar Q$ and not top-blind: **824,965 of 824,965**, exactly one pattern each; top-blind 0; kind D 0; none 0; not pair-free 0. Twelve logs, each complete with exit status 0; `runs_report.py`: every partition of the list has a verdict, none is missing (`runF/report_all.log`) |
| floor | every $K_5>\frac{1172211}{248}$: smallest $\frac{302547}{64}=4727.2969$, largest $\frac{1173333}{248}$; 24 values of $K_5$ on three levels of $H_5$ |
| $\omega_5$ | smallest $\frac{55}{32}$ (at $K_5=\frac{9380085}{1984}=4727.8654$) |

So (QB) holds for run F by this program, on the leaves directly.

## 3. Run G: $f=\tau=4725$: the parts received so far [computed; not yet the complete recorded set]

Input: 14 part files (`part_copy1_m0` to `_m6`, `part_copy2_m0` to `_m5`, `_m13`; zips and sha256 in `runG/inputs_sha256.txt`), each an orbit file of the solvers' orbit program.

| check | result |
|---|---|
| exact values per part (`omega_part.py`) | on every line of all 14 files: $\Phi_5$, $\omega_5$ and the column $K$ equal to mine; $\lvert\mathrm{Stab}\rvert\cdot$orbit size $=\lvert G_5\rvert$; every $K_5>4725$ (smallest $\frac{4688139}{992}=4725.9466$); smallest $\omega_5=\frac{55}{32}$ |
| distinct orbit representatives | 38,667 |
| kind test, `kdtest`, on every one | $\bar Q$ 8,016 (one pattern each); kind D only 30,651 (one plane each, the free label in a fourth block); top-blind 0; **none 0**; not pair-free 0 (`runG/report_parts.log`) |

The binding test is the one on the merged orbit file of the complete run; the expected set has $8{,}075+30{,}651=38{,}726$ orbits.

## 4. Run I: probe, the fourth kind, the expected set [computed]

- Probe (`solvers/runs/runI_probe_orbits.zip`, sha256 `19922c1b…cdf7`; 1,787 orbits with $K_5$ from 4724.1230 to 4724.7150): `kdtest`: $\bar Q$ 159, kind D only 1,628, top-blind 0, none 0, "(QBD) HOLDS". Exact $K_5$, $13440H_5$, $\omega_5$ equal to the columns of the file on 1,787 of 1,787 lines. Smallest $\omega_5$: $\frac{27}{16}$.
- The three representatives of the fourth kind sent by the orchestrator (`runI/newkind3.txt`; `structure/new-kind-4724.md`): `kdtest`: pair-free, 0 systems, 0 planes, verdict NONE on all three; $K_5=\frac{4686459}{992}$, $\omega_5=\frac{41}{16}$ exactly.
- **The structure agent's expected recorded set at the floor $\frac{4686459}{992}$** (`structure/expected-runI.zip`, sha256 `39b785cf…a59b`; 141,511 orbits): exact $K_5$, $13440H_5$, $\omega_5$ equal to the file on 141,511 of 141,511 lines; every $K_5>f$ (smallest $\frac{4686471}{992}=4724.2651$); smallest $\omega_5=\frac{25}{16}$. `kdtest` on all 141,511: $\bar Q$ 10,092, kind D only 131,419 (one plane each, free label in a fourth block), top-blind 0, none 0; my verdict equals the kind column of the file on all 141,511 lines (`runI/report_expected.log`). If run I records exactly these representatives, (QBD) and ($\Omega$1) by my programs are done.

## 5. The probe at 4722 (`solvers/runs/probe4722_sample.zip`, an estimate run, not a certificate) [computed]

The 33 orbits that the structure agent's `kind_test` calls NONE: `kdtest` agrees on all 33 (pair-free, no $\bar Q$ system, no plane of kind D); exact $K_5$, $13440H_5$, $\omega_5$ equal to the file on all 33. Further (`blind4_test.py`; the test is positive, with the class partition of $Q_4^*$, on the 11 orbits of kind E):
- none of the 33 is 4-blind;
- the 29 orbits with $K_5=\frac{9369699}{1984}=4722.6305$ ($\omega_5=\frac{81}{32}$) are one label away from the E family: moving one label gives a 4-blind partition whose class partition has $13440H_4=4774$ and six blocks of sizes 3, 3, 4, 4, 8, 8 (`run4722/none33_efamily.log`);
- the other 4 ($K_5=4722.5239$, $4722.4973$, $4722.4173$ twice) are not within two label moves of any 4-blind partition (`run4722/none4_blind.log`);
- no single-label neighbour of any of the 33 is top-blind, $\bar Q$ or of kind D (13,349 neighbours, `run4722/none33_neighbours.log`).

## 6. How to repeat

`g++ -O2 -o kdtest src/kdtest.cpp`, `g++ -O2 -o komega_list src/komega_list.cpp`. Unzip the parts of a run, take the third field of every line of the `shard_N.above` files, `sort -u`, then `./kdtest FILE` (about 90 partitions per second and thread; the last lines of the output are the counts) and `python3 src/omega_file.py FILE FLOOR`. `src/runB_compare.py` compares the engine's numbers on each leaf line with `komega_list`. For orbit files: `python3 src/omega_part.py PARTFILE FLOOR`. `src/runs_ingest.py` and `src/runs_report.py` do this for runs F and G. The paths in the scripts are those of my machine.
