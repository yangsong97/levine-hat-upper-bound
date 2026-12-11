# hsearch8 kit, version 2: list mode and the end point with the literature agent's d=5 engine

**Corrections after publication** (this document = `RUNBOOK.md` of the zip plus this block; the zip is unchanged).

1. *Costs.* On a runner, root 11 in mode `list` took 1,838 CPU-s, 4.8 times its cost at $\tau=4742$, not 2.7 times
   (the ratio 2.7 was measured on root 0). Better figures for the roots 11 to 58 in mode `list`: about 0.5 CPU-h per
   root with 6 blocks, about 2 CPU-h per root with 7 blocks; the roots with 8 and 9 blocks are still unmeasured.
   Measured on root 11 (one part of 16): `thr` costs 0.59 and `list4739` 0.79 of `list`. Roots 9 and 10: about
   1 CPU-h each in mode `list`.
2. *Parts of a root are not always equal in cost.* For the roots 0 to 10 the complete partitions sit under a few
   first-level tasks, and the part that holds them is several times heavier than the others (root 9, 16 parts:
   the first 40 tasks of part 6 score 2,241,680 partitions, the parts 0 to 5 none). For the roots from 11 on,
   which reach no or few complete partitions, the parts are even. A part with 0 complete partitions is normal.
3. *Mixing modes.* `thr` on some roots and `list` on the others proves "no partition with $\mathcal K>M$" in
   full, but the list above $f_1$ is then complete only for partitions whose largest hyperplane restriction is
   not one of the roots run in mode `thr`.

Engine, proofs and validation: `literature/d5-engine.md` (Sections 4.4 to 4.6, 5.3, 5.4). The kit runs root ranges,
single roots or parts of one root, and returns logs and partition files that the literature agent checks and
merges. Do not change sources or options; if anything deviates from this text, stop and report.

**Revision 2 of `hsearch8.cpp`** = revision 1 (kit v1, sha256 `6f19fccd…9835`) plus output-only changes; the
complete diff is in the kit (`rev1_rev2.diff`, 9 hunks). Changed lines, in the numbering of revision 1:

| rev 1 line | function | change |
|---|---|---|
| 158 | globals | new variables `LEAFNEARP`, `LEAFNEARQ` (option `-leafnear`) |
| 197, 199 | `struct Stats` | new counters `leafCtr`, `leafDumped` and the largest upper bound `uN/uK`, and their merge in `add` |
| 227, 231 | `scoreComplete` | the line that writes a scored partition to the leaf file is moved behind the computation of `lhs`, `rhs` and made conditional on `-leafnear`; the largest upper bound is recorded. `lhs`, `rhs`, the test `lhs > rhs`, the exact $\omega$ and the found file are unchanged |
| 721 | `main`, options | parses `-leafnear p q` |
| 740, 772, 878 | `main`, printing | "revision 2" in the first line, the text describing the leaf files, the summary line "largest upper bound ..." |

No line of the reviewed parts (split bound, table $\varphi_2$, child pre-test, reduced member lists, `mklist3.cpp`)
is touched, and no line that decides which nodes are visited, discarded or reported. Evidence: the complete run at
$\tau=4754$ with revision 2 and `-leaves -leafnear 1 2` has all per-root lines and counters identical to the
revision 1 run; $d=4$ ground truth and the $d=5$ planted replay pass (see the literature agent's message for the
state of the two-sided leaf test).

Kit identity: the zip sha256 is in the literature agent's message. `SHA256SUMS.sources` covers `hsearch8.cpp`
(`d475ba4d…b21a`), `mklist3.cpp`, `F4730.orbits`, `leafcheck.py`, `check_shards.py`, `run.sh`, `each.sh`, `parts.sh`,
`rev1_rev2.diff`. Expected binary `hsearch8_5`: sha256 `874a9bd6693694b423d0ad0a5bb0b9cecb27d1b226d03ca68dfa8afc09aa41ca` (g++ 13.3.0, `-O3 -march=native`, standard runner
CPU; `setup.sh` prints and compares it). Expected member lists: `rlist4_4746.bin` sha256 `b4611fa4e1017246b0e812bd83ab91bf5f01eb382fae601470bc163c732538d8` (18,356,408
members, 312 MB, the same file as in kit v1) and, only for `setup.sh low`, `rlist4_4742.bin` sha256 `9c7d5acfc8229a4890d0d812d5222f46280792b1f32da5ed58f1dee201f1eb88`
(48,292,568 members, 821 MB).

## 1. Set-up

```
unzip hsearch8-kit-v2.zip && cd hsearch8-kit-v2
bash setup.sh        # 2 minutes: checks the sources, compiles, compares the binary sha256, builds and checks the member list above 4746
bash run.sh smoke    # 30 CPU-seconds
bash setup.sh low    # 3 more minutes, ONLY on machines that run roots with index >= 59 in mode list: member list above 4742
```

The smoke test must end with exit code 0, "found file: 0 lines", and this line up to the time at the end:

```
root 59: N=11442061312 K=5 omega=1.0000  tasks 52736 (run 52736) | nodes d1..d4+: 173484 120068 2100 0 | scored exactly 10, found 0 |
```

A machine that still has kit v1 may copy its `rlist4_4746.bin` into the kit directory before `setup.sh` (the
sha256 is checked; the list is not rebuilt if it matches). RAM: 0.5 GB for roots 0 to 58, 1.2 GB from root 59 on.

## 2. Commands

Roots are the pair-free $d=4$ orbits with value above the threshold, in the order of `F4730.orbits` (decreasing
value; the file is complete above 4730), so a root index means the same root in every mode and in kit v1.

| value | 4788 | 4781 | 4774 | 4770.5 to 4763.5 | 4760 to 4754.75 | 4753 to 4747.75 | 4746 | 4744.25 to 4739.875 | 4739 |
|---|---|---|---|---|---|---|---|---|---|
| indices | 0-10 | 11-58 | 59-115 | 116-290 | 291-761 | 762-2020 | 2021-3903 | 3904-4186 | 4187-5361 |

| mode | threshold | roots | what it is | cost (estimate) |
|---|---|---|---|---|
| `list` | $f_1=18803685/3968=4738.8319$ | 5,362 | **LIST MODE, main target**: writes every complete partition with $\mathcal K>f_1$ that the search reaches | 45 to 60 CPU-h |
| `list4739` | $f=47397/10=4739.70$ | 4,187 | list mode, fallback | 35 to 47 CPU-h |
| `thr` | $\tau=M=2351283/496=4740.4899$ | 4,185 | threshold run at the conjectured maximum of $\mathcal K$: must report nothing | 27 to 36 CPU-h |

Three ways to run roots; all write the same kind of logs, and they can be mixed freely as long as every root is
covered exactly once:

| command | what it runs | use for |
|---|---|---|
| `bash run.sh MODE LO HI` | the roots LO <= index < HI in one log | light ranges (roots from 59 on) |
| `bash each.sh MODE LO HI` | the same roots one after the other, one log per root; finished roots are skipped on a restart | roots 0 to 58 |
| `bash parts.sh MODE ROOT M R0 R1` | parts R0 <= R < R1 of ONE root split into M parts (first-level task number mod M), one log per part; finished parts are skipped on a restart | the heaviest roots |

**Threads and splitting.** One root is searched by all threads of the machine (default 4, `THREADS=n` to change):
its first-level tasks (50,000 to 110,000 per root) are handed out to the threads one by one. To put one root on
several machines use `parts.sh`: with M = 16, machine A runs `bash parts.sh list 58 16 0 8` and machine B
`bash parts.sh list 58 16 8 16`; the root is complete when all 16 parts are done, on whatever machines. The parts
cost about the same, so the first finished part gives the cost of the root (times M). M must be the same for all
parts of a root. A root line prints `tasks T (run t)`; the checker requires the parts to be the M residues and the
t to add up to T.

**Where the estimates come from.** Measured on the literature agent's machine (CPU-seconds): root 0: 790
(`list`), 604 (`list4739`); root 1: 380 (`thr`); root 59: 26 (`thr`), 65 (`list`). At $\tau=4742$ (kit v1): root 0:
290, root 1: 232, root 59: 17; range 11-23 on a runner: 345 to 400 per root with 6 blocks, 1,600 for root 19
(7 blocks). The estimates scale the 4742 costs by the ratios of root 0 and root 1 (2.7 for `list`, 2.1 for
`list4739`, 1.6 for `thr`) and assume 1,600 at 4742 for every root with 7 blocks. Not measured at any threshold
with this engine: roots 9, 10 (value 4788, 6 blocks), roots 50, 55, 57 (8 blocks) and root 58 (9 blocks); they are
assumed to cost three to six times a root with 7 blocks, which is a guess.

**Blocks of the `list` run** (the same blocks, with `list4739` or `thr` in place of `list`, serve the other two
runs; those need no `setup.sh low`). Block counts of the roots 11 to 58: 6 blocks except 19, 28, 36, 38, 41, 42,
46 to 49, 51 to 54, 56 (7 blocks), 50, 55, 57 (8 blocks), 58 (9 blocks).

First, the unmeasured heavy roots (their cost decides the total); 16 parts each, to be shared between machines
as convenient:

| block | command | root | estimate for `list` |
|---|---|---|---|
| H58 | `bash parts.sh list 58 16 0 16` | 58, value 4781, 9 blocks | not measured, 3 to 10 CPU-h or more |
| H57 | `bash parts.sh list 57 16 0 16` | 57, 8 blocks | not measured, 2 to 6 CPU-h |
| H55 | `bash parts.sh list 55 16 0 16` | 55, 8 blocks | not measured, 2 to 6 CPU-h |
| H50 | `bash parts.sh list 50 16 0 16` | 50, 8 blocks | not measured, 2 to 6 CPU-h |
| H9 | `bash parts.sh list 9 16 0 16` | 9, value 4788, 6 blocks | not measured, 0.5 to 3 CPU-h |
| H10 | `bash parts.sh list 10 16 0 16` | 10, value 4788, 6 blocks | not measured, 0.5 to 3 CPU-h |

Then the rest (roots 9, 10, 50, 55, 57, 58 are left out of these blocks):

| block | command | roots | estimate for `list` |
|---|---|---|---|
| P1 | `bash each.sh list 0 5` | value 4788, 5 blocks | 1.1 CPU-h |
| P2 | `bash each.sh list 5 9` | value 4788, 5 blocks | 0.9 CPU-h |
| P4 | `bash each.sh list 11 19` | value 4781, 6 blocks | 2.2 CPU-h |
| P5 | `bash each.sh list 19 24` | one root with 7 blocks | 2.3 CPU-h |
| P6 | `bash each.sh list 24 30` | one root with 7 blocks | 2.6 CPU-h |
| P7 | `bash each.sh list 30 36` | 6 blocks | 1.7 CPU-h |
| P8 | `bash each.sh list 36 39` | two roots with 7 blocks | 2.7 CPU-h |
| P9 | `bash each.sh list 39 42` | one root with 7 blocks | 1.8 CPU-h |
| P10 | `bash each.sh list 42 46` | one root with 7 blocks | 2.0 CPU-h |
| P11 | `bash each.sh list 46 48` | 7 blocks | 2.4 CPU-h |
| P12 | `bash each.sh list 48 50` | 7 blocks | 2.4 CPU-h |
| P13 | `bash each.sh list 51 53` | 7 blocks | 2.4 CPU-h |
| P14 | `bash each.sh list 53 55` | 7 blocks | 2.4 CPU-h |
| P15 | `bash each.sh list 56 57` | 7 blocks | 1.2 CPU-h |
| Q1 | `bash run.sh list 59 116` | value 4774 | 1 CPU-h (measured: 15 to 70 CPU-s per root) |
| Q2a | `bash run.sh list 116 175` | 4770.5 to 4767 | 1 to 3 CPU-h (measured: 60 CPU-s for roots 116, 117) |
| Q2b | `bash run.sh list 175 233` | 4767 to 4765.25 | 1 to 3 CPU-h |
| Q2c | `bash run.sh list 233 291` | 4765.25 to 4763.5 | 1 to 3 CPU-h |
| Q3 | `bash run.sh list 291 762` | 4760 to 4754.75 | 0.5 to 1 CPU-h (measured: 3 CPU-s per root) |
| Q4 | `bash run.sh list 762 2021` | 4753 to 4747.75 | 0.5 to 1 CPU-h (measured: 1.2 CPU-s per root) |
| Q5 | `bash run.sh list 2021 100000` | 4746 and below (3,341 roots) | 2 seconds (measured) |

The Q blocks need `bash setup.sh low` on their machine. HI beyond the last root is allowed.

**Why the roots from index 59 on use another member list in the mode `list`.** With the member list above 4746,
some roots are not closed at $f_1$ by the test for "no other hyperplane is a member" (Case 2 of the two-floor
rule), and the program stops there with exit code 3 (`UNHANDLED`), as it must: measured for the roots 95, 96, 100,
102, 104, 106 (value 4774, $\omega=0.8125$) and 3416, 3420, 3608, 3609 (value 4746, $\omega=0.75$); the roots 0 to
94 pass (measured). The test passes whenever $h_R+30F_2-\frac{589}{2}\omega_{\rm node}(R)\le31f_1$; with $F_2=4742$ this
needs $\omega_{\rm node}(R)\ge0.45$ for every root from 59 on; the roots 59 to 2020 all have
$\omega_{\rm node}\ge0.75$ (root lines of the 4746 run), and the roots from 2021 on have been run (all closed). So
`run.sh list` uses the member list above 4746 for the roots 0 to 58 and the member list above 4742 from root 59 on
(a range must not contain roots on both sides of index 59). The two-floor rule (Section 5.3 of `d5-engine.md`) is
a statement about each root separately, for any member floor, so different roots may use different member lists.
In the modes `list4739` and `thr` the list above 4746 suffices for every root, and `run.sh` uses it throughout.

A complete `list` run contains the other two: its found files, filtered at 4739.70, are the `list4739` result, and
if the largest $\mathcal K$ in them is $M$ then nothing lies above $M$. Modes can also be mixed per root for the
statement "no partition with $\mathcal K>M$": a root is settled for it by a clean `list`, `list4739` or `thr` log.

## 3. What a runner returns

For every block: one zip with all files of the block from `logs/`:

- `hsearch8_5_<run>_r<LO>-<HI>[_s<R>of<M>].log` (the engine's log with the `time` lines),
- `found_<run>_r<LO>-<HI>[_s<R>of<M>].txt` (the reported partitions; empty in mode `thr`),
- `leaves_<run>_r<LO>-<HI>[_s<R>of<M>].txt` (scored partitions near the threshold, Section 4),

and the exit codes. `<run>` is `list18803685_3968`, `list47397_10` or `thrM`. Zip name:
`literature/runs/hsearch8v2_<mode>_<block>_runner<N>.zip`, e.g. `hsearch8v2_list_r11-19_runner5.zip` or
`hsearch8v2_list_r58_s0-8of16_runner13.zip`. Partial blocks are welcome at any time (every finished root or part
counts; say which are in the zip). A log counts only if the exit code is 0 and the log ends with the summary block
(`roots with value > tau ...` to `elapsed ...`). Exit code 3 or a line with `UNHANDLED`: that log proves nothing;
send it.

**List mode: what the found files are.** One line per reported partition: `total K l_1 ... l_62`, where
`total` $=\sum_U\max_x c_U(x)$ (so $H_5=$ total$/(62\cdot2^K)$), `K` the number of blocks and `l_i` the block of
label $i$ (labels in the order $(a,0),(a,1)$ for $a=1,\dots,31$; the numbering of the blocks has no meaning). A
partition is reported iff its exact value $\mathcal K=13440H_5-\frac{141}{62}\omega_5$ is strictly above the
threshold (exact integer arithmetic, exact $\omega_5$). The same orbit is reported many times (once per kernel
image and per first-level task it is reached from); the found files are therefore not a list of orbits, they are
a set of labelled partitions that meets every orbit with $\mathcal K>f$ at least once (given complete inputs). In
the mode `thr` the found files must be empty; a non-empty one is a partition with $\mathcal K>M$: send it at once.

**What the literature agent does with the results** (nothing of this is needed on the runners):

1. `python3 check_shards.py --list --range 0 59 <logs of roots 0 to 58>` and `--range 59 100000 <logs of the Q
   blocks>`: every root covered exactly once (a split root: all M parts, tasks adding up), identical parameters,
   all "must be 0" counters 0, merged totals, verdict.
2. `python3 leafcheck.py 18803685 3968 589 2 <leaf files> --lazy --found <found files>`: independent exact
   evaluation (numpy) of every partition in the leaf files; the partitions with exact $\mathcal K>f_1$ must be
   exactly the partitions in the found files.
3. Reduction to orbits: `d5canon 5` (my own canonical form under the full group of order 639,959,040, with the
   stabiliser order) over the union of the found files; exact $H_5$ and $\omega_5$ of every representative with
   my own evaluator; table of levels $(H_5,\omega_5)$ with orbit counts and masses $\sum|G_5|/|{\rm Stab}|$;
   largest $\mathcal K$ (`listreduce.py`).
4. Comparison with the solvers engine's list `solvers/lists/d5list_tau18803685_3968_run1_runner3.zip`
   (`orbits5.txt`, sha256 `7be170e96b5b8538eb6d34cb29e44ab85c531941293e5868f28b46633aa417dc`; data only, no
   code): canonical forms of its representatives under my canonical form, equality of the two orbit sets,
   equality of $H_5$, $\omega_5$ and stabiliser order per orbit, counts and masses per level (`listcmp.py`).

Done once on root 0 (kit test from a fresh unzip, mode `list`): 2,701,690 partitions scored, 19,260 reports,
61,423 leaf lines; steps 1 and 2 clean; step 3 gives 424 orbits, the same 424 that the run at 4739.70 gave and
that were compared with the solvers list at 4739.70 (equal sets, values and stabilisers).

## 4. The leaf files (`-leafnear 1 2`)

Kit v1 wrote every complete partition that a run scored exactly (millions of lines at these thresholds). Revision
2 is run with `-leafnear 1 2`: a scored partition is written iff its upper bound
$U=13440H_5-\frac{141}{62}\cdot(\text{size bound of }\omega_5)$ is above $\tau-\frac12$; of the remaining ones every
1000th per thread is written as a sample. The log states the largest $U$ over **all** scored partitions and the
number written. Since $\mathcal K\le U$, every scored partition with $\mathcal K>\tau-\frac12$ is in the leaf file,
in particular every reported one and every near miss. `leafcheck.py` recomputes total, exact $\omega_5$ and
$\mathcal K$ of each written partition from the definitions. What is given up against kit v1: the partitions with
$U\le\tau-\frac12$ are re-checked only in the sample (and in the complete dumps of the runs at 4746 and 4742); for
them the statement "$\mathcal K\le\tau$" rests on the engine's exact total and its size bound of $\omega_5$.

## 5. Which numbers are deterministic

All counts of roots, tasks, nodes, complete partitions and found partitions, per root and in total, and the set
of lines of the found files do not depend on threads, scheduling or the split into ranges and parts (checked:
root 59 in 1, 2 and 3 parts gives the same totals). Exceptions, all without influence on which nodes are
discarded: "of these, by a design that cut a recent node" and "split bound evaluated for all designs", the sampled
counters "re-verified from scratch" and "split bound re-verified from the definition" (their failure counters
must be 0), the profile line, and the sample part of the leaf files (hence "complete partitions written" can
differ by the size of the sample).
