# Verifier 2: the class trees of level 6 at the thresholds of the level-5 floor 585615/124 (the "ladder" of `reductions/corollary-S9-F.md`, Section 3)

Author: Verifier 2 (independent check; my own exact checker on my own roots). Version 1, 2026-11-12, 21:04 UTC by the machine clock.
Labels: **VERIFIED by own computation** (my checker, my roots, my thresholds, run on my machine; the generator is a producer of certificates and decides nothing), **by my checker, run by the fleet** (the same packet run by others; I read the records), **data** (a file of another agent used for comparison only), **not checked**.

Units: $13440\,H$. $f'=\frac{585615}{124}$, $f_6=\frac{M+62f'}{63}=\frac{49194601}{10416}$, $\theta_X=f_6+\frac{103}{186}w_X$ (recomputed in `verification2/corollary-S9-F-check.md`).

## 1. Verdict

**All 1,306 trees: VERIFIED by own computation.** In addition all 1,306 are accepted by my checker in the fleet run (24 parts), with the same numbers.

| family | roots | threshold $\theta$ | own computation | fleet records | statement certified |
|---|---|---|---|---|---|
| $N_A$, $N_B$ | 2 | $\frac{98410111}{20832}$ | 2 of 2 | 2 of 2 | $n_E=2$ (one exempt leaf each): above $\theta$ $\Rightarrow$ 2-blind with a top |
| 5 UV class nodes | 5 | $\frac{98410111}{20832}$ | 5 of 5 | 5 of 5 | $n_E=0$: $13440H_6\le\theta$ for every pair-free completion |
| 14 pair class nodes | 14 | $\frac{32802409}{6944}$ | 14 of 14 | 14 of 14 | $n_E=0$: $13440H_6\le\theta$ for every pair-free completion |
| children of the 178 kind-D class nodes | 1,013 | $\frac{264553}{56}$ | 1,013 of 1,013 | 1,013 of 1,013 | $n_E=0$: $13440H_6\le\theta$ for every pair-free completion |
| E roots (74 class nodes, 30 children of the 6 ED nodes) | 104 | $\frac{98417321}{20832}$ | 104 of 104 | 104 of 104 | $n_E=0$: $13440H_6\le\theta$ for every pair-free completion |
| F class nodes other than FD | 84 | $\frac{787352267}{166656}$ | 84 of 84 | 84 of 84 | $n_E=0$: $13440H_6\le\theta$ for every pair-free completion |
| children of the 12 FD nodes | 84 | $\frac{787352267}{166656}$ | 84 of 84 | 84 of 84 | $n_E=0$: $13440H_6\le\theta$ for every pair-free completion |

Totals of my own run: 1,306 roots, 217,660 inner nodes, 11,439,961 leaves, 212,122,343,044 bytes of certificate stream, none stored. Rule (P) closes 681 leaves with verdict B (bounds $\frac{14155}{3}$: 29, $\frac{14135}{3}$: 478, 4705: 116, $\frac{14095}{3}$: 58) and 2 with verdict E (exempt): one in the tree of $N_A$ and one in the tree of $N_B$, both with 8 free class labels, which the rule allows because $\frac{14155}{3}\le\theta_T$. Rules (R) and (S) do not occur.

These are the tree statements (TT), (UV), (PP), (DD), (EE) and (FF) of Proposition S9a-F at the thresholds of its Section 3: (G$_N$, $\theta$) for every root $N$, in the stronger form "$13440H_6(P)\le\theta$ for every pair-free completion" everywhere except at $N_A$ and $N_B$, where the form is "every pair-free completion with $13440H_6(P)>\theta$ is 2-blind with a top". For the D, ED and FD class nodes the roots are the children by rule (L), which gives (G$^L_N$, $\theta$) for the node.

## 2. What was run

- **Checker**: `treechk6.cpp`, unchanged (sha256 10f72917409d85c053cd266da128fd1f017432635dd2a02cfdee3dddb72d3a9c); integers only; rules (D), (F), (S), (R), (P) as in its header. It is the checker of `verification2/level7-trees-check.md` and `level7-plateau-check.md`.
- **Roots and thresholds**: `roots1306.txt` of `verification2/ladder-check-packet.zip` (sha256 7f57948ae8a30c12b031233afeadfffce6a61757e54e75255e1f25447fe6e0d9; the file be41b1c161be2b35f0f06ce2579d5bb04768cb0d389185acbc7a0c708d250bce), built by `mk_ladder_roots.py` from my own lists: $N_A$, $N_B$ from the definition; the UV and pair class nodes as I verified them for Theorems UV and PP; my rule-(L) children of the 178 class nodes of Theorem D; the 74 class nodes of Theorem E and my 5 children of each ED node; the 84 needed class nodes of Theorem F other than FD (each checked to be a case of my own enumeration, one in each of my classes) and my 7 children of each of the 12 FD nodes. The 1,306 strings are distinct. **Data comparison:** they are the same set, with the same thresholds, as the 1,306 root strings of the designs agent's runner packet (`designs/tests/ladder-runner-packet.zip`, sha256 5172413c21dde53d5b7237738092699470f7beaf41db1e16d87c04b51207381c, `roots/root_strings.txt`).
- **Driver**: `ladder_check.py` of the packet: the root is looked up in my file (a key that is not one of my roots is refused), root and threshold given to the checker come from my file, the stream is hashed as it is read and never stored; one record `NAME.chk` per root with the complete output of the checker.
- **Producer of the own run**: the designs agent's generator `nclose` in the state of `designs/tests/level7-D-children.zip` (built on my machine), called as `nclose NODEFILE P Q --line i --rounds 128 [options] --cert -`, where NODEFILE is written from my `roots1306.txt` (so it works on my root strings) and the options are `--ruleP2 --classfirst` for $N_A$, $N_B$, `--ruleP2 --classp` for the D children and none otherwise. 1,306 of my records were made with this producer. The run took from 18:22 to 21:03 UTC on my machine (4 cores, 4 pipes at a time).
- **Second producer**, on a sample: the reductions agent's generator `pbb` (version 17; rules (F), (D) only). Accepted by my checker at the same thresholds: 22 roots of the families UV, pair, D children, E, F in the driver test (`dev_tests.log` in the packet) and three children of an FD node: F1D_00_b2 (743 inner nodes, 57,701 leaves, 1,855,594,578 bytes); F1D_00_b3 (657 inner nodes, 50,821 leaves, 1,581,199,357 bytes); F1D_00_new (804 inner nodes, 76,081 leaves, 4,379,664,794 bytes). The last one is a stream of 4.4 GB.

## 3. The own run, by family

| family | roots | closed at the root | inner nodes | leaves | rule (P), verdict B | exempt leaves | deepest leaf | largest leaf bound | bytes of stream | largest tree |
|---|---|---|---|---|---|---|---|---|---|---|
| $N_A$, $N_B$ | 2 | 0 | 2,363 | 59,594 | 508 | 2 | 11 | $\frac{2933596}{621}$ | 215,577,148 | NA (57,756 leaves, 210,151,513 bytes) |
| 5 UV class nodes | 5 | 2 | 14,401 | 546,743 | 0 | 0 | 11 | $\frac{37073855}{7848}$ | 3,341,265,936 | UV00 (546,689 leaves, 3,341,124,868 bytes) |
| 14 pair class nodes | 14 | 8 | 5,597 | 204,832 | 0 | 0 | 9 | $\frac{595205}{126}$ | 1,676,690,616 | PAIR04 (154,749 leaves, 1,161,082,849 bytes) |
| children of the 178 kind-D class nodes | 1,013 | 783 | 71,021 | 2,755,050 | 173 | 0 | 11 | $\frac{264553}{56}$ | 20,296,883,875 | QD_1_2 (619,499 leaves, 5,270,394,046 bytes) |
| E roots (74 class nodes, 30 children of the 6 ED nodes) | 104 | 53 | 84,439 | 4,689,772 | 0 | 0 | 7 | $\frac{32938055}{6972}$ | 73,296,756,314 | ET00 (685,133 leaves, 9,150,956,913 bytes) |
| F class nodes other than FD | 84 | 72 | 5,562 | 444,302 | 0 | 0 | 5 | $\frac{1658270}{351}$ | 15,591,683,925 | F2T_00 (221,561 leaves, 7,869,906,856 bytes) |
| children of the 12 FD nodes | 84 | 0 | 34,277 | 2,739,668 | 0 | 0 | 7 | $\frac{20182705}{4272}$ | 97,703,485,230 | F2D_02_b7 (218,311 leaves, 5,989,078,214 bytes) |

The largest leaf bound of the D children is $\frac{264553}{56}$, the threshold itself: rule (D) accepts a leaf with bound $\le\theta$, and the statement is $13440H_6\le\theta$. The numbers of every root are in `own_table.tsv`; the records are in `own_records.zip`.

## 4. The fleet run with my packet (by my checker, run by the fleet)

The orchestrator's fleet ran the designs agent's runner packet, which pipes each stream into two checkers; the second is my driver, unchanged. Its records: `designs/tests/ladder-results/ladder_part_P_checker2.zip`, $P=1,\dots,24$ (24 zips; sha256 of the output of `sha256sum *checker2*.zip` in that directory: 54fa618392d3b16839c821d5f61215081ccabb0af669025ff95ec3ee1f632df8). Read with `ladder_collect.py` and `fleet_collect.py`:

- 1,306 records, each root in exactly one zip, **1,306 accepted, 0 not accepted**; no file that is not a record of one of my roots. The verdict of each record was derived again from the stored output of `treechk6`; name, family, threshold and root equal my `roots1306.txt`; the hash of the roots file and of the checker source is the right one on every record; one checker binary hash on all machines (730e944c27073b95a97f245ce8f70c965ab3ddeb4c2ada9685aadd1459e87085, the one built on my machine).
- Totals: 217,660 inner nodes, 11,439,961 leaves, 212,122,343,009 bytes, rule (P) verdict B 681, exempt leaves 2 (the same two leaves as in my run).
- Against my own records: 1,156 roots with the same stream (bytes and sha256); 150 roots with another stream and the same numbers (inner nodes, leaves, largest leaf bound, rule (P), exempt leaves). **Computed** (`numbering_vs_stream.log`): all 150 are D children whose line in the designs agent's list numbers the blocks otherwise than in the order of first occurrence, which is the numbering of my root lines (the generator's stream can depend on the block names of the root); every root whose list line is numbered in the order of first occurrence has the same stream in both runs. 
- **Data:** the 1,306 fleet streams have the bytes and sha256 of the designs agent's sizing tables (`designs/tests/level7-next-floor-sizing.zip`, sha256 08e9649073c20997ed4589c739e87868ec8ac65b8108517f302182d7aec911c3), family by family, as multisets (`cmp_sizing_fleet.log`); of my own streams 1,156 do (`cmp_sizing_own.log`): all but the 150 just named.

What the fleet records are: text written on the runners' machines by my driver. I can see that they are complete, consistent with my roots file and with my own run; I cannot see whether a runner used an unmodified binary. They are a second run, not the basis of the verdict of Section 1.

## 5. Controls

- The self-test of the packet and `dev_tests.log`: a stream given for another root, a truncated stream and an empty stream are rejected; a key that is not one of my roots (also: a root with one more label placed) is refused; a root given with other block names is found; a lower threshold in the roots file rejects the same stream.
- `controls_own.py` (10 roots: NB, UV01, PAIR12, DT_0_0, NA, QD_4_0, DD_77_0, ED03_b3, F1Q_03, F1D_01_b4): the generator is run again as in the own run, and the driver is given a roots file in which the threshold of this root is the largest leaf bound of its accepted tree minus $\frac{1}{1000}$. The stream has the same sha256 as in the own run and is **rejected** in all 10 cases. So the verdict depends on the threshold and on the leaf with the largest bound.

## 6. What this does and does not establish

Established: the six families of tree statements that Proposition S9a-F needs for the rung at $f'=\frac{585615}{124}$, hence (by (F1)) for every larger $f'$ with the same $w_X$.

Relied on, checked elsewhere: rules (F), (D) (`d6-light-check.md`); rule (P), Proposition P-leaf and the tree statement with exempt leaves (`theorem-P-C1-check.md`, given $\max H_4=\frac{57}{160}$, which I did not check); rule (L) and that these class nodes suffice (Theorems UV, PP, D, E, F: `universal-nodes-check.md`, `theorem-D-check.md`, `theorem-E-check.md`, `theorem-F-check.md`); Proposition S9a-F (`corollary-S9-F-check.md`).

**Not checked:** the generators (they are producers); the designs agent's checker and the first-checker lines of the fleet run; anything about a level-5 run at this floor: run K (strict floor $\frac{18739679}{3968}$, to be read at $f'=\frac{585615}{124}$) was started at 20:21 UTC and has no record yet, so (CERT$'_f$), the record statements (J1) to (J5) and the values $w_E=\frac{39}{16}$, $w_F=\frac{331}{128}$ on a record are open, and with them the bound of this rung.

## 7. Files

`verification2/ladder-check-packet.zip` (checker, roots, driver, collector, self-test). `verification2/ladder-trees-check-logs.zip`: `own_run.py`, `own_run.log`, `own_table.tsv`, `own_records.zip` (the 1,306 records of my run), `own_pbb/` (the three records with the second producer), `pipe_pbb.py`, `fleet_collect.py`, `fleet_collect.log`, `fleet_table.tsv`, `cmp_sizing.py`, `cmp_sizing_own.log`, `cmp_sizing_fleet.log`, `controls_own.py` with its logs, `numbering_vs_stream.py` with its log, `mk_report.py`, `write_report.py` (every number of this report is read from the records by these two scripts).
