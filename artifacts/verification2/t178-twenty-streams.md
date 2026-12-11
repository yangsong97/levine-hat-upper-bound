# Verifier 2: the 20 trees of (T178) that are not stored — what my records hold

Verifier 2, 19 November 2026, 00:37 UTC. Version 1.

**The statement checked.** `reductions/integer-ranges.md`, version 2 (sha256 8206c2db9e4be21c65749378ce9f9b939096791c80b7b57db184f9281ea813b7), Section 0.7, and `reductions/integer-ranges-degenerate-A.md` (8ac2162f4258ececc144db36a024eabef22b86c5e25e358f14790f4219360e69), Section 4.4: of the reductions agent's 1,013 trees of (T178), 20 are not stored and were not read again by its published checker (13 with leaves of rule (R), 7 of the 10 that the pipe machines closed; 5,238,976,232 bytes together), and "each of the 20 is among the 35 streams that Verifier 2 produced itself with the same generator and read with its own checker, with the byte count and the sha256 of the manifest".

**Answer: confirmed, 20 of 20,** with the precisions of Section 3. Nothing was produced again for this note. Everything below is [computed] from stored files by `t178_20.py`, `rows20.py`, `logmatch.py` (in the zip), unless it is marked as read.

**Files read.** `reductions/kindD-closures.zip` (0369b4526caf4d753fabbb467fd6b46174f76b02bdf7f32f2979bb131e710590; package version 3): its `manifest.txt` (283,163 bytes, 391661416c7cb13d091eda2ca1b75bd05b30298599ec2a07e6f28b1b15709ced; 1,013 lines) and the list of its members. `verification2/theorem-D-check-code.zip` (5a06aa8511563426ad3c33d7e5599f232de85fbfc402330e6867629718e5a9c8), the archive of my report `theorem-D-check.md` (b2d90e38c0eaaba9014855a6907b20ec1116c40956acc6a7f81f70735076bf7d): members `dtrees/redpipe_r2.txt` (10,367 bytes, a960d76016d89fd7cb834e6fd77c6e6941c689de7198a1a4d124f2975f5e0b17, 35 lines; my file on disk is the same), `dtrees/redpipe_r2.log` (8,392 bytes, b842755ce7ea28b451d1ae4cd624826f2d58cff20c25abc0b4ed11ee11ab9c12), `dtrees/redpipe.py` (ab6d60add83a6f9236be1b8b7cf9d7dd806f275bd6ee5237579a11a90219f5f3), `trees/treechk5.cpp` (f518ec2572ce6aa32d4c07087691283b104b70d834d52f97c34477c78004fb49).

## 1. Which 20, and where they stand in my record

The manifest has 1,013 lines. 915 children have a member in `trees/`, 98 have none. 38 lines have `checker=fast-stream` (28 with `rules=DFR`, 10 with `src=pipe-machine`). My record `redpipe_r2.txt` has 35 lines; all 35 are among these 38; the three that are missing are `qd000_c02`, `qd001_c02`, `qd002_c02`. Of my 35 lines, 15 are children with a stored tree and **20 are children without one**. These 20:

| line of `redpipe_r2.txt` | child | inner nodes | leaves of rule (D) | leaves of rule (R) | largest bound of a (D) leaf | bytes | sha256 of the stream |
|---|---|---|---|---|---|---|---|
| 1 | `dt000_c00` | 129 | 3316 | 5 | 1403324/297 | 14477344 | `42999ded55f34c47ef12ac73bc8b1f6c6c6b08446221d76c30f3463ff9e57259` |
| 6 | `dt000_c01` | 810 | 26334 | 27 | 14685295/3108 | 173313266 | `ee9039efe55c5980dc97a3757df37b1846d48cfe309b1a7349b15fa89a505177` |
| 7 | `qd000_c00` | 2325 | 76231 | 0 | 160772825/34026 | 399487249 | `8c96b8431ff2e9179de97c08a9812809d2ae6bc33fc5af284af122bfb1645737` |
| 8 | `qd001_c00` | 2168 | 74397 | 0 | 91301170/19323 | 412601352 | `7821719c8bb5b9fefbb0cb0851f786bd55b8bdae24ac755e01a3b8ba3f1240f9` |
| 9 | `qd001_c01` | 2772 | 94089 | 0 | 5665274/1199 | 532872430 | `5e681f6564534ad63b3c64a95d70623d81c2e86131c33f42f64e09f708ec8936` |
| 10 | `qd002_c00` | 1265 | 40907 | 0 | 4209973/891 | 209040612 | `207f035d4cb5c91be7d49aebc0daa692cae097429a6d26d0117f78b11f6ed436` |
| 11 | `qd000_c01` | 6924 | 241587 | 0 | 44055895/9324 | 1416782686 | `5e9e5ad3b31b0cc4ab99e3e6d36b12a2742baa4f58fb820abb2d48992ee44410` |
| 12 | `dd040_c02` | 311 | 10832 | 11 | 5258924/1113 | 83099433 | `55bb490e94bd8a0a0c2362fb9edd758e6419a1057357687256118c0def94fbe3` |
| 13 | `qd002_c01` | 2828 | 94445 | 0 | 11354174/2403 | 496802352 | `7b6b1d08f32901c91d6497fa92e3de5d2beae1fd1cf0b25f09e49c1337b312ad` |
| 14 | `dd041_c04` | 512 | 19431 | 4 | 10376099/2196 | 169068754 | `0f41e3748f703c9be8a61f9dd0e343c571a1982f52770a719e3d0e4f52eccb2a` |
| 15 | `dd040_c04` | 765 | 31343 | 8 | 44339395/9384 | 331391908 | `68f42081cc03d8b1f76dcb1dfece291a8153f93a98f2b3bc4e011288b9d0f63e` |
| 16 | `dd042_c03` | 292 | 8432 | 5 | 40951565/8667 | 42804209 | `afc9dbc3ff40df8c8fe0ebaebbed34083c8f97497fa34a5bbbe7000af3f3bf93` |
| 17 | `dd042_c02` | 396 | 13371 | 0 | 24253420/5133 | 93669383 | `f382c499cfa3fc105915af1eec83a5083da48799c86ad64c8a766499c5fa0c61` |
| 18 | `dd043_c03` | 239 | 7416 | 1 | 48818695/10332 | 46119391 | `ce62aebf72e61246db96f36b72d469105fe42ed86969d7f5b9300d435ec56268` |
| 19 | `dd042_c04` | 627 | 24332 | 1 | 19930045/4218 | 221693572 | `d9a6ca5264bd0e29203fb30493ccd7413e5e4b041ecbe0fc12d855bbd618d995` |
| 20 | `dd043_c04` | 483 | 18886 | 1 | 19930045/4218 | 175172836 | `626fdc1b29090f62f3f95a9105ad0a83c1875bb1013c8205a21a86310c26ffba` |
| 21 | `dd044_c03` | 323 | 10798 | 3 | 3472874/735 | 77479737 | `bb80a1762e179fc03d69601210f48105d55ebff0be7e7703a6958aec2cdcd98d` |
| 22 | `dd077_c00` | 68 | 1572 | 1 | 31340890/6633 | 5831909 | `842dae2ced5eecac89e340449c41c0106d568aa51bb91fe31c8d108cc30e7751` |
| 23 | `dd077_c01` | 410 | 13148 | 7 | 26804920/5673 | 80772565 | `10e8606aaa917a73f9c7ab6efcbd599a092834b0ebcc622c6e64cce13fb47a76` |
| 35 | `dd044_c04` | 635 | 25402 | 3 | 10291049/2178 | 256495244 | `24c5e4bf281681ce06576d2c188b2391724b7b024cba750e3c109d8e5dfde0d8` |

Sums over the 20: 24,282 inner nodes, 836,269 leaves of rule (D), 77 of rule (R), **5,238,976,232 bytes**, which is the figure of the audit. 13 of the 20 have `rules=DFR` in the manifest, and each of these 13 has at least one leaf of rule (R) in my record; the 77 leaves of rule (R) are the sum of the fields `rleaves` of the manifest. 7 have `src=pipe-machine`. Every line says `CLOSED`. The largest bound of a (D) leaf is at most 4725 in every line (the largest is 91301170/19323).

## 2. Equal to `manifest.txt`: 20 of 20

For each of the 20, compared with the line of the **present** `manifest.txt`: byte count equal 20 of 20; sha256 equal 20 of 20; inner nodes equal 20 of 20; leaves (my leaves of rule (D) plus rule (R) against the field `leaves`) equal 20 of 20. For the other 15 lines of my record: byte count and sha256 equal 15 of 15.

Of the 20 result lines, 17 are also in the console log `redpipe_r2.log` with the same text; the lines 1, 6 and 7 are from the first start of the run, whose console output I did not keep (the result file was appended to by both starts).

## 3. Which checker read them, and the precisions

1. **The checker is `treechk5`, for all 20** (and for all 35). Read in `redpipe.py`, the driver that wrote the record: each stream goes through a pipe into `treechk5 ROOT 4725 1`, where ROOT is **my own child** of the class node (not the root line of the package; the driver stops if the child of the package is not one of my children), and a child is entered as `CLOSED` only if `treechk5` ends with exit status 0 and prints "root closed: YES". It was not `treechk6`. `treechk5` has the three limits ($W\le2\cdot10^9$, weights $\le2\cdot10^9$, at most 16 blocks); by Corollary W$'$ of `checker-W-range-scan.md`, an exit status 0 of `treechk5` on a stream with (H18) implies that `treechk6` accepts the same stream with $n_E=0$.
2. **"The same generator".** The generator was the reductions agent's `pbb`, built by me on 12 November from the file `pbb.cpp` of its package version 2 (the copy on my disk has sha256 1317f74b959b759d67949f7ff996ef11dca398771cd9d5e2849c17e78f2be810). The member `pbb.cpp` of the present package has the same sha256, and this is the hash that the audit names. It was called as in the package's pipe driver (`pbb raw 128 4724.9999999 rec 1 30`, one thread, with `PBBRULER=1` for the lines `DFR`). The command lines of the two starts (12 November, 11:41 and 11:46 UTC) are in the transcript of my session; the result file does not hold them.
3. **Against which manifest.** On 12 November the driver compared each stream with the manifest of package **version 2** (657dd9b8...; "stream equal to the package's: yes" in all 35 lines), and my report says that version 3 was not unpacked. Section 2 above is a comparison of my stored record with the manifest of the present package, version 3, made today. So the sentence of the audit is right for the present manifest.
4. **Where the two numbers of my record come from.** The byte count is the number of bytes that `treechk5` itself read (its output line "stream: … bytes", source line 205). The sha256 is computed by the system program `sha256sum` on a copy that `tee` makes in the pipe; it is not computed inside the checker. That the bytes hashed are the bytes that the checker read rests on `tee`, as for the 1,306 streams; the byte count inside the checker equals the byte count of the manifest in all 20 cases. The driver does not test the exit status of the generator.
5. **What is not stored.** For a closed child the driver deleted the output file of `treechk5`; what is kept is the one result line of the table. So the number of invalid entries of each of these streams, which `treechk5` printed, is not in my record. The scales and weights of these 20 streams were not scanned by me (the streams are not stored).

## 4. Files (`verification2/t178-twenty-streams.zip`)

`t178_20.py`, `t178_20.log` (the comparison with the manifest); `rows20.py`, `rows20.log` (the table and the sums); `logmatch.py`, `logmatch.log` (result lines against the console log); `tr_redpipe.py`, `tr_redpipe.log` (the command lines of the run in the transcript).
