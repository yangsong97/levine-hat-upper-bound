# Reduction of a closure run with a record of a million orbits ("bit path")

Solvers agent. Programs: `part_compare.py`, `reduce_leaves_x.sh` (on every machine), `close_accept_bits.py` (centre). They replace
`reduce_leaves.sh` / `close_accept_parts.py` (RUNBOOK-v7-G.md, README Section 12) when the orbit files of the machines are too large
to publish (run I: 141,511 orbits, 0.1 to 0.6 MB per machine; a run at 4722: about 1.4 million orbits, the orbit files of 100
machines together 150 to 200 MB per copy). Nothing changes in the engine, in `d5orbits_stream`, in the digests or in the node checks.

## 1. What is needed from a run

(CERT'_f): every pair-free Q with K_5(Q) > f is top-blind or G_5-equivalent to a recorded leaf. For the bound the centre must know
the set R of orbits of the recorded leaves, to give it to the kind tests and to the exact omega_5 table. In the bit path R is
obtained as R = { x_i : some machine set bit i } + (new orbits, published in full), where x_0, ..., x_(E-1) are the orbits of the
expected file X with K_5 > f (strict), in the order of the file.

## 2. On a machine (tag T, its shards), `reduce_leaves_x.sh NAME T F_NUM F_DEN X SHARD...`

Steps 1 to 4 are those of `reduce_leaves.sh`, unchanged:
1. `check_d5_runs_lowmem.py --digest`: leaf lines per root against the `above=` counts of the log; per-root digests -> `shard_i.leafdig`.
2. `verify_closed.py`: every closed node is top-complete by the foreign program -> `shard_i.closedcheck`.
3. the foreign program on every recorded leaf: `nodes L, top-complete 0` -> `leaves_T.tbcheck`.
4. `d5orbits_stream` on the leaf files -> `part_T.txt` (stays on the machine): one line per orbit of the leaves of T: the canonical
   representative (the image of an input leaf under a verified element of G_5), the integers S5, m, Wt recomputed by code
   independent of the engine and equal to the engine's values at every leaf of the orbit, |Stab|, orbit size, number of leaves.
New:
5. `part_compare.py part_T.txt X F_NUM F_DEN seen_T.bits new_T.txt`. X: lines "representative K_5 ..." ('#' lines skipped); the
   lines with K_5 > f are numbered 0..E-1 in file order (a representative twice in X is an error). For every line of `part_T.txt`:
   K_5 = 3360 + (13440 S5 - 141 Wt)/(248 2^m) as a fraction; it must be > f (else error); if the representative is x_i, the K_5 of
   line i of X must be equal exactly (else error) and bit i is set; otherwise the complete line goes to `new_T.txt`.
   So: seen + new = number of orbits of T, and the orbits of T are exactly { x_i : bit i set } + the lines of `new_T.txt`.
6. `part_T.manifest` (version 2): per shard the number of leaf lines and the sha256 of its leaf file; the verdict lines of 1 to 3;
   number of orbits and sha256 of `part_T.txt`; the line of step 5: `orbits O; expected E expected_sha256 ...; seen S bits_sha256 ...;
   new N new_sha256 ...`.
7. zip: `shard_i.log`, `.meta`, `.out`, `.leafdig`, `.closedcheck`, the manifest, `leaves_T.tbcheck`, `seen_T.bits` ((E+7)//8 bytes),
   `new_T.txt`, `ORBITS_T.txt` (report of d5orbits_stream). For 1.44 million expected orbits the bit file is 180 KB before compression.

## 3. At the centre, `close_accept_bits.py DIR F_NUM F_DEN X` (the zips of all machines of one copy, flat)

1. `check_d5_runs_lowmem.py DIR`: `D5 CLOSURE COVERAGE OK` (all roots, counts, leaf digests, closed-node verdicts), as before.
2. `check_floor.py DIR`: registered floor of the d=4 list.
3. Manifests: every shard in exactly one manifest with the leaf count of its log; per tag: foreign verdict `top-complete 0` on exactly
   its n leaves; report of d5orbits_stream `D5ORBITS OK` on n leaves with all engine values confirmed and O orbits, 0 not above f;
   the comparison was made with THIS file X (sha256 and E); bit file: length, sha256, number of bits = S, no bit beyond E; file of new
   orbits: sha256, N lines; S + N = O.
4. The expected file itself, recomputed here: `d5orbits_stream` on the E representatives -> `DIR/expected_orbits5.txt`. Required:
   every output representative is a representative of X and the output has E lines (so every x_i is the canonical form of its own
   orbit and the E lines are E different orbits); the exact K_5 from the recomputed integers equals column 2 of X; all above f; the
   foreign program says `top-complete 0` on the E representatives. (Pair-freeness of the x_i is not tested separately: an x_i
   that is not pair-free cannot be recorded, since every leaf of the engine is pair-free, and would be reported as MISSING.)
5. Union of the bit files. An expected orbit with no bit is MISSING: every x_i is not top-blind and above f, so a complete run
   must record it; a missing one is an error of the run or of X. The acceptance stops.
6. New orbits: `merge_d5_orbits.py` on all `new_T.txt` -> `DIR/new_orbits5.txt` (equal representatives must carry equal integers);
   none is a representative of X; not top-blind and pair-free by `check_top_nodes.py` (own) and `tb_node_check` (foreign).
7. `DIR/exceptions5.txt` = R as an orbit file in the format of `d5orbits`: for the expected orbits the lines of step 4 (integers
   recomputed at the centre; the column "input leaves" is 1), for the new orbits the merged lines. It is the input of
   `exceptions_exact.py` (per orbit: representative, K_5, 13440 H_5, omega_5), `omega_table.py` and the kind tests.
Last line: `CLOSURE ACCEPTED: f = ...: L leaves recorded in O orbits; expected orbits with K_5 > f: E; missing 0, new 0: the recorded
set equals the expected set`, or `CLOSURE ACCEPTED WITH NEW ORBITS: ... new N ...` (the new orbits are in `DIR/new_orbits5.txt`: findings,
they get the kind test), or `CLOSURE ACCEPTANCE FAILED: ...`. `--partial`: some machines only (`PARTIAL, NOT AN ACCEPTANCE ...`).
Two copies: `check_d5_runs_lowmem.py DIR1 DIR2` (`RERUN IDENTICAL`: every per-root count and per-root leaf digest, so the two copies
recorded the same leaf lines at every root) and `cmp DIR1/exceptions5.txt DIR2/exceptions5.txt`.

## 4. Why R is right, and what is not checked centrally

- No recorded orbit is lost: every leaf line of T is read by `d5orbits_stream` (its report states the number of leaves, compared with
  the logs), its orbit has a line in `part_T.txt`, and `part_compare.py` puts every line either on a bit or into `new_T.txt`
  (S + N = O is checked centrally). If the canonical form were not canonical (two representatives for one orbit), an orbit could
  come out as "new" although X contains it under another representative: it is then reported, never dropped.
- A bit is set only for an orbit that the machine recorded with exactly the K_5 of X.
- Compared with the parts path, the centre no longer sees the per-orbit leaf counts and does not re-merge the orbit files of the
  machines; it sees, per machine, the bits, the new orbits and the counts. As in every run, what rests on a machine is that its
  published files were produced from its leaf files by the commands of the runbook; the second copy on other machines must give the
  same per-root leaf digests, the same union of bits and the same new orbits.
- X is a prediction, not an input of the proof: the certificate holds with R whatever X is. X only decides which orbits are
  published as bits and which in full.

## 5. Tests (solvers agent's machine; `bits_test.sh`, output `bits_test.out`)

- Run I reference shard 63/64 (169,365 leaves, 16,437 orbits) with the expected file of run I: seen 16,437, new 0; `exceptions5.txt`
  has the same representatives and integers as the parts path.
- Three tags over four single-root shards at f = 4725 (265 + 543 + 0 leaves): 131 orbits, equal to the parts path.
- The same with an expected file from which 40 of the recorded orbits were removed (and three lines moved): 40 new orbits reported,
  the recorded set unchanged.
- Refusals: a tag compared with another expected file; a flipped bit in a bit file; a shard without manifest; a line removed from a
  file of new orbits; a wrong K_5 in the expected file (`part_compare.py` stops); an orbit not above f; a copy with shards missing.
- Complete copy: run D copy S (64 shards, 127,234 closed nodes, no leaves), three tags: `D5 CLOSURE COVERAGE OK`, `D5 FLOOR OK`,
  `CLOSURE ACCEPTED`.
Not tested: a complete copy with leaves through this path (none exists at a floor with an expected file of this size).
