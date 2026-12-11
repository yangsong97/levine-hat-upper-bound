# The second pass over the 1,306 streams of the fleet build: every line and every entry against the form of the generator

Designs agent. Version 1, 19 November 2026. Files: `designs/tests/treecheck2p-W-range-pass2.zip`.

**What this page is.** The W note (`designs/treecheck2p-W-range.md`, version 2, sha256 `ce5fd345a2b84915e40c50887a4b8c55f29d4d4c7c8947e972f962b80f9ec615`) measured the numbers in the 1,306 certificate streams of claim C12 with a first scanner, `wscan`. Its Section 6.3 named what that scanner does not count: an entry with a `W` line and another rule line (excluded there only indirectly, with a record of `treechk6`), the form of the lines after the keyword, leading zeros, two `blk` lines in an entry, repeated identifiers and repeated block strings. It announced a second pass with the strict scanner `wscan2`, which counts these and also weights given twice. This page is the result of that pass.

All 1,306 streams were written again on my machine by the generator of the fleet packet, and every byte went to `wscan2`, which compares every line and every entry with the five kinds of entries that the generator writes. `wscan2` checks no rule and decides nothing. It is a program of mine that nobody else has read. No fleet job was started; nothing published was changed.

**Tags.** [measured] counted in this pass, log named; [code] read in a source, file and lines named; [records] read in a stored file; [tested] run, log named; [carried] statement of another document, named.

## 0. Result

1. **The streams are those of the fleet build** [measured: `wscan2_all.log`, `pass2_summary.log`]: 1,306 of 1,306 streams have the byte count and the sha256 of `ladder.tsv` (212,122,343,009 bytes in all); generator and scanner ended with exit code 0 for all of them; no problem counted by the driver.
2. **Every entry is exactly of one kind** [measured]: 11,658,304 entries = 217,660 inner nodes + 11,439,961 leaves of rule (D) + 0 complete partitions + 0 leaves of rule (R) + 683 leaves of rule (P); the sum holds stream by stream, for 1,306 of 1,306.
3. **All 31 counters of deviations are 0 in all 1,306 streams** [measured] (Section 3). Among them: no entry with a `W` line and another rule line; no entry with two `W` lines; no `W` line that is not `W`, one space and a plain number; no `SYM` line; no line of an unknown kind; no line off its form; no identifier out of order; no block string in two entries; no weight given twice (no direction and sign with two weight lines in an entry, no pattern twice in a line).
4. **The first pass is confirmed root by root** [measured]: for 1,306 of 1,306 roots the two scanners agree in bytes, sha256, lines, entries, inner nodes, `W` lines, weight lines, weights, largest $W$, largest weight, most blocks, largest $126\cdot2^kW$ and leaves of (P). Largest $W$ 8,256; largest weight 8,256; most blocks at an entry with $W$ 13; largest $126\cdot2^kW$ 2,064,642,048, a factor $4.5\cdot10^9$ below $2^{63}$.
5. **What follows for the W note.** The statement of its Section 6.3, "no entry of the 1,306 streams has a `W` line together with another rule line", no longer rests on a record of `treechk6`: it is counted directly. The three forms of entries of its Section 6 do not occur in the 1,306 streams, and neither does any other deviation from the form of the generator that `wscan2` can see.
6. **Weights given twice** [code: `treecheck2p.cpp`, lines 146 and 34]: `treecheck2p` keeps the weights of an entry in the order read, and if a direction, sign and pattern is given twice it uses the value read last. Whatever table results is then tested as a certificate, so a repeated weight cannot make it accept a table that is not a certificate; it could only make two checkers that treat a repetition differently test different tables. No weight is given twice in the 1,306 streams, so this had no effect there.

## 1. What ran

[tested: `wscan2_all.log`] `python3 wscan_all.py <fleet packet> ./wscan2 wscan2_all.tsv`, the driver of the first pass with the strict scanner in the place of `wscan`. For every line of `ladder.tsv` (sha256 `757315ac9f852e1b39e55205dfb10de7bf4ed6a20dc5629f6651b47a0a9d7ddd`) it runs

    nclose LIST NUM DEN --line LINE --rounds 128 [options of the line] --cert -

with one thread, hashes and counts the bytes, and writes the same bytes to `wscan2`. Four pipes at a time; nothing is stored except one line per root. From 00:10 to 01:22 UTC on 19 November, 4,345 s of wall time (72 minutes); sum of the times of the 1,306 pipes 17,370 s.

| program | sha256 |
|---|---|
| generator `nclose`, the binary of the fleet build | `0db3b2de68bcf3adf5e765ad7205d722c4c7ad290ca9d8481de9d6699562137f` |
| `wscan2`, built with `g++ -O2 -std=c++17 -o wscan2 wscan2.cpp` | `56faab7acc411e2431502c1e86e2e0380b3f41177dbabdcfbdceb8b8dae93bc4` |
| `wscan2.cpp` (the file of `designs/tests/treecheck2p-W-range.zip`) | `196879e8d816f29f348b58535035df487e064d094ea851ee5b374e15311a46d7` |
| `wscan_all.py` (the file of the same zip) | `fa4051ae1e2b9d14b76cbd628765d8d841455ec73b3f39e879be0548ab4fc99c` |

The form that `wscan2` reads [code: `wscan2.cpp`, lines 3 to 14, written from `nclose.cpp` of the fleet packet, lines 92 to 96, 101, 102]: a stream is a sequence of entries, every line ends with a newline, and an entry is a line `NODE <id>`, a line `blk <126 characters>`, and then exactly one of

- (B) `BRANCH <id> <a>`;
- (P) `RULEP <id> <p> <u> <v> <six characters> <nL> <nF>`;
- (R) `RULER <id> <p> <u> <v> <n> <a_1> ... <a_n>`;
- (C) `W 1` and no further line, for a block string without a free label;
- (D) `W <W>`, then weight lines `w <a> <+ or -> <z>:<v> ...`, then `sumPstar <s>`, then `N <n>`.

Numbers are decimal digits without a sign and without a leading zero, below $2^{63}$; one space between fields; nothing after the last field.

## 2. By family

[measured: `pass2_summary.log`]

| family | roots | byte count and sha256 equal to `ladder.tsv` | exit codes 0 | bytes | entries | inner nodes | leaves of (D) | complete partitions | leaves of (R) | leaves of (P) | roots with a deviation | sum of the 31 counters | equal to the first pass | largest $W$ | largest weight | most blocks at an entry with $W$ | largest $126\cdot2^kW$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TT: $N_A$, $N_B$ | 2 | 2 | 2 | 215,577,148 | 62,467 | 2,363 | 59,594 | 0 | 0 | 510 | 0 | 0 | 2 | 8,001 | 8,001 | 8 | 76,656,384 |
| UV | 5 | 5 | 5 | 3,341,265,936 | 561,144 | 14,401 | 546,743 | 0 | 0 | 0 | 0 | 0 | 5 | 8,256 | 8,256 | 10 | 262,176,768 |
| $\bar Q\bar Q$ | 14 | 14 | 14 | 1,676,690,616 | 210,429 | 5,597 | 204,832 | 0 | 0 | 0 | 0 | 0 | 14 | 8,256 | 8,256 | 11 | 238,081,536 |
| D children | 1,013 | 1,013 | 1,013 | 20,296,883,840 | 2,826,244 | 71,021 | 2,755,050 | 0 | 0 | 173 | 0 | 0 | 1,013 | 8,256 | 8,256 | 11 | 266,305,536 |
| E | 104 | 104 | 104 | 73,296,756,314 | 4,774,211 | 84,439 | 4,689,772 | 0 | 0 | 0 | 0 | 0 | 104 | 8,256 | 8,256 | 13 | 921,231,360 |
| F | 168 | 168 | 168 | 113,295,169,155 | 3,223,809 | 39,839 | 3,183,970 | 0 | 0 | 0 | 0 | 0 | 168 | 8,256 | 8,256 | 13 | 2,064,642,048 |
| **all** | 1,306 | 1,306 | 1,306 | 212,122,343,009 | 11,658,304 | 217,660 | 11,439,961 | 0 | 0 | 683 | 0 | 0 | 1,306 | 8,256 | 8,256 | 13 | 2,064,642,048 |

In all: 426,822,588 lines; 11,439,961 `W` lines, in every stream as many as its leaves of (D) and complete partitions together; 368,967,754 weight lines; 32,957,966,743 weights; most blocks of any block string 13.

## 3. The 31 counters

[measured: `pass2_summary.log`] Sums over the 1,306 streams.

| counter | what it counts | sum |
|---|---|---|
| `entries_off_form` | entries that are not exactly of one of the five kinds (B), (P), (R), (C), (D) of Section 1 | 0 |
| `entries_W_and_other_rule` | entries with a `W` line and a `BRANCH`, `RULEP`, `RULER` or `SYM` line (form 1 of the W note) | 0 |
| `entries_two_W` | entries with two or more `W` lines (form 2 of the W note) | 0 |
| `entries_two_rule_lines` | entries with two or more of the lines `BRANCH`, `RULEP`, `RULER`, `SYM` | 0 |
| `entries_no_rule` | entries with no `W` line and no rule line | 0 |
| `entries_no_blk` | entries without a `blk` line | 0 |
| `entries_two_blk` | entries with two or more `blk` lines | 0 |
| `entries_order` | entries whose lines are not in the order written by the generator (`blk`; then the rule line, or `W`, the weight lines, `sumPstar`, `N`) | 0 |
| `entries_rule_id_differs` | entries whose rule line has another identifier than the `NODE` line | 0 |
| `entries_blk_seen_before` | entries whose block string is that of an earlier entry of the stream | 0 |
| `lines_off_form` | lines that do not have exactly the form of their kind: the keyword, one space between fields, plain numbers without sign, without a leading zero and below $2^{63}$, nothing after the last field | 0 |
| `lines_before_first_NODE` | lines before the first `NODE` line | 0 |
| `empty_lines` | empty lines | 0 |
| `lines_ctl_or_non_ascii` | lines with a byte below 0x20 or above 0x7e (a tab and a carriage return are among these) | 0 |
| `lines_leading_blank` | lines that begin with a space or a tab | 0 |
| `SYM_lines` | `SYM` lines | 0 |
| `lines_unknown_kind` | lines whose first field is none of `NODE`, `blk`, `BRANCH`, `RULEP`, `RULER`, `SYM`, `W`, `w`, `sumPstar`, `N` | 0 |
| `last_line_without_newline` | streams whose last line does not end with a newline | 0 |
| `W_not_digits` | `W` lines that are not `W`, one space and a plain number (form 3 of the W note) | 0 |
| `W_zero` | `W` lines with the value 0 | 0 |
| `id_not_increasing` | `NODE` lines whose identifier is not larger than that of the `NODE` line before | 0 |
| `id_not_previous_plus_1` | `NODE` lines whose identifier is larger than the one before but not by 1, or a first identifier that is not 0 | 0 |
| `blk_off_form` | `blk` lines that are not 126 characters of `.`, `0` to `9`, `a` to `z` with the block names in the order of their first use | 0 |
| `half_placed` | directions with one label placed and the other free, over all block strings | 0 |
| `BRANCH_dir_not_free` | `BRANCH` lines whose direction is not free in the block string of the entry | 0 |
| `w_dir_not_free` | weight lines for a direction that is not free | 0 |
| `w_line_repeated` | weight lines for a direction and a sign that have a weight line earlier in the same entry | 0 |
| `z_not_below_K` | weights whose pattern number is not below $2^k$ | 0 |
| `z_repeated_in_line` | weights whose pattern number stands earlier in the same weight line | 0 |
| `weight_zero` | weights with the value 0 (the generator writes none) | 0 |
| `weights_above_W` | weights above the $W$ of their entry | 0 |

## 4. Against the first pass and against the fleet records

- Per root, `pass2_table.tsv` (1,306 lines) has the byte count and sha256, the entries by kind, the sum of the 31 counters, the largest $W$, weight, number of blocks and $126\cdot2^kW$, and whether the values equal those of the first pass (`wscan_all.tsv` of the W note): yes for 1,306 of 1,306.
- The totals are those of the W note: 426,822,588 lines, 11,658,304 entries and 11,439,961 entries with $W$ are the sums of the 1,306 records of `treechk6` [records: `records.log` of the W note, Section 3.3]; 217,660 inner nodes and 683 leaves of (P) are the sums of the first pass [measured there, Section 3.4].
- The byte count and the sha256 of each stream are those of `ladder.tsv`, which are those that both pipelines of the fleet recorded for the bytes they read, for 1,306 of 1,306 roots (W note, Section 3.1) [records].

## 5. What this pass does not show

- It checks no rule: not (F), (D), (R), (P), and not the walk of a tree. That an entry has the form of a leaf of (D) says nothing about its weights being a certificate.
- `wscan2` has been read by nobody but me. Its test is Section 6.1 of the W note: on a base stream of the fleet build and 29 changed streams it reports a deviation in 29 of the 29 changed streams and none in the base stream [tested: `wforms.log` in `designs/tests/treecheck2p-W-range.zip`].
- The streams were written again today; they are not the bytes of 12 November themselves. They are the same bytes as far as a byte count and a sha256 can show.
- The repetition of a pattern in a weight line is counted for pattern numbers below $2^{20}$ [code: `wscan2.cpp`, lines 27 and 62]; a pattern number of $2^k$ or more (with at most 13 blocks here) is counted by `z_not_below_K`, which is 0.

## 6. Files

`designs/tests/treecheck2p-W-range-pass2.zip`: 171,869 bytes, sha256 `ce86b39ed1e14ca2eb4cad450c33705a081a1efba47dd051e649b677b82fb9ab`.

| file of the zip | what |
|---|---|
| `wscan2.cpp`, `wscan_all.py` | the scanner and the driver, copies of the files of `designs/tests/treecheck2p-W-range.zip` |
| `wscan2_all.log`, `wscan2_all.tsv` | the log of the pass and one line per root with everything `wscan2` printed (sha256 of the table `deca8916990d6e1a18a8df4eb99093b695b396fc3208f9008c95470f0d40b9af`) |
| `pass2_summary.py`, `pass2_summary.log`, `pass2_table.tsv` | the tables of Sections 2 and 3 and the table per root (sha256 `4ab5f03d5237013cd7027874bd2532635beff67cc83faab022e411b0de77fb53` and `77277960c5a8eb296b2f1d9530fa554acbeab7b50c32e1347ead2fb6b762bc8e`) |
| `README.txt`, `SHA256SUMS` | |
