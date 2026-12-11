# An upper bound for Levine's hat game with two players

**Yang Song, with AI assistance (Factory Droid)**

**Result.** For the value $V_2$ of Levine's hat game with two players,

$$\frac{7}{20}\ \le\ V_2\ \le\ \frac{1785064249}{5079674880}\ <\ 0.3514131 .$$

The upper bound was obtained on 12 November 2026. The lower bound $7/20$ is not ours (Buhler et al., see Credit). The gap to $7/20$ is less than $0.0014131$.

**Status, in plain words.**

- The proof is computer-assisted. It consists of a chain of theorems, proven in the paper, and thirteen computational claims, each established by programs.
- Everything here (text, proofs, programs, checks) was produced by sessions of one AI model in one project ("workstream") run by one person. See [AI-USE.md](AI-USE.md).
- The result was **verified inside that project only**: by separately written programs and by second readings of every statement and proof, all made by other sessions of the same AI model.
- It is **not peer reviewed**. **No human has read the proofs.** No human has verified the mathematics or the programs.
- The known defects and limits are listed below ("Standing caveats"). They are part of the result.

**A lower value has been announced by others.** On 5 December 2026 a public repository, `sheilman77/levine_hat_problem`, announced the upper bound $449/1280 = 0.35078125$ for the same constant. On 8 December 2026 its proof was not public (the manuscript and the certificates named in its manifest were not in the repository), so it could not be checked from here. The bound of this repository is therefore **not the lowest announced value**. The paper says the same, with these dates. Where an older document in this repository says "best", "new" or "no source claims a bound below 17/48", read it as a statement of 12 November 2026 (the literature searches behind those sentences were made on 11, 12 and 18 November 2026).

## The argument in brief

The paper is [paper/hat-game-bound.pdf](paper/hat-game-bound.pdf) (stage 11 of 10 December 2026, 463 pages, sha256 `ea6743ebb8495df939bfbc734a2951168d6b1512f408dba1217489657384570a`). Its Section 1.3 gives the method on one page. In short:

1. *Relaxation* (Buhler et al.). For every $d$, $V_2 \le \max_P H_d(P)$, where $P$ runs over the partitions of the $2(2^d-1)$ non-constant affine functions $\mathbb{F}_2^d \to \{\pm 1\}$ ("labels") and $H_d$ is an explicit average of maxima. A partition is pair-free if no block holds a function and its negative; pair-free partitions attain the maximum.
2. *Descent.* $H_d(P)$ is at most the average of $H_{d-1}$ over the $2^d-1$ hyperplane restrictions of $P$, minus a multiple of an "oscillation" $\omega_d(P) \ge 0$ that the restrictions inherit. With corrected values $K_d = 13440\,H_d - \kappa_d\,\omega_d$ for $d = 5, 6, 7$ (constants $\kappa_d > 0$): $13440\,V_2 \le \max K_7$ over the pair-free partitions of level 7, and for $d = 6, 7$ the value $K_d(P)$ is at most the average of $K_{d-1}$ over the restrictions of $P$.
3. *Level 5, by a search.* Every pair-free partition of level 5 with $K_5 > 585615/124$ is of one explicit type ("top-blind") or lies in one of 1,028,383 recorded orbits, each of one of four explicit kinds (20,163 + 1,008,205 + 13 + 2). This is the search called run K: 30,090 roots, 352,761,625 leaves, run twice on different machines. An earlier search of the same kind at a higher floor (run J) and a bound $K_5 \le 2351283/496$ for all pair-free partitions of level 5 are used as well.
4. *Level 6, by theorems and certificates: two statements.* (a) The gap: every pair-free partition of level 6 with $K_6 > f_6 = 49194601/10416$ is of one explicit type ("2-blind with a top"). A partition above $f_6$ has two restrictions above the floor of level 5; for each pair of their types a theorem puts the partition among the completions of finitely many explicit partial partitions, and 1,306 certificate trees (217,660 inner nodes, 11,440,644 leaves), read by a checker in exact integer arithmetic, settle these. (b) The bound: $K_6 \le M_6 = 14058613/2976$ for every pair-free partition of level 6. This rests on run J and on earlier certificate trees of the same kind at other thresholds, not on the 1,306 trees.
5. *Level 7, by a theorem, in two cases.* A partition of level 7 with two restrictions that are 2-blind with a top has $13440\,H_7 \le 599302/127$. Every other pair-free partition of level 7 has $K_7 \le (M_6 + 126 f_6)/127 = 1785064249/377952$, by (a), (b) and the descent. The second number is the larger one, so $13440\,V_2 \le 1785064249/377952$, which is the bound.

No exhaustive search at level 6 or 7 is part of the argument. The inputs $\max H_4 = 57/160$ and $\max H_5 \le 17/48$ come from earlier work (see Credit) and were established again with programs written in this project.

## Standing caveats

These are taken from row 46 of the project's status board, [status/STATUS.md](status/STATUS.md) (its caveats (i) to (xi)). That file is an extract: the board without its log, from the project's file of 19 November 2026, whose sha256 is `675f941fca5d7456510847e1dfadd8c830a9ac3e8a2c3845db385ec26d4c684f`. The board has the full wording and the names of every report; the paper's Section 9 says the same at length. Shortened here, not softened:

1. **One model did everything.** All proofs, all programs and all checks come from sessions of the same AI model. "Independent" below means: a separate session, with separately written code or its own reading. It never means a human or another model.
2. **One level-5 engine** (`d5glue`, version 7.3) is behind run K. No second, separately written engine ran at this floor. The two latest additions to the engine were read by one other agent only and tested against the older version on a control shard, a reference job and 16 roots. One engine rule (G13, in every level-5 run since engine version 4) has a verified proof, but was tested against an independent enumeration only at nodes with at most 3 free vectors, while real runs enter that mode with 8.
3. **Second copy of run K.** Copy 2 published manifests, not orbit files. That its orbit files equal those of copy 1 rests, for 73 of the 76 jobs, on a hash computed on the machine of the job; three orbit files were compared byte for byte. The record was merged from copy 1.
4. **The expected record is a prediction**, used for comparison. Completeness of the record rests on the run and its closure checks.
5. **One generator of certificates.** The certificates of the 1,306 trees come from one generator. A generator decides nothing; the checkers do. A second generator produced 25 of the roots only.
6. **The inputs** $\max H_4 = 57/160$ and $\max H_5 \le 17/48$ are assumed in the verdicts on the later steps; they have their own evidence (paper, Section 9.3).
7. **Scripts of the record path.** Two scripts (reduction of the leaves to orbits; acceptance from part files) were read, not tested with separate tests. Independent of them: the leaf total of the record equals the leaf total of the engine logs (352,761,625), and three separate checks of every recorded line.
8. **A lemma was stated without a hypothesis its proof needs** (Lemma S0, the node form of the pair-free reduction; found 18 November 2026). Without the hypothesis the statement is false. A check of every place where the chain uses it found each inside the hypothesis. That check was made inside the project, by the same model; its report lists what it did not cover.
9. **A defect in the tree checkers** (found 18 November 2026). Every tree checker used in the chain except `treechk2` to `treechk6` does part of its arithmetic in 64-bit integers without a limit on the numbers it reads, and accepts a crafted certificate with a false statement. Step 3 of [REPRODUCING.md](REPRODUCING.md) shows this. No run of the chain is shown wrong. The bound now rests on `treechk6`, for which a range proposition is proven and was read by a second agent; the 1,306 certificate streams were produced again and measured to lie far inside the exact range of the second checker. Limits that stay: the streams of the original run are not stored; their byte counts and hashes were computed on the machines of the jobs; the proposition assumes that the binary executes the source.
10. **Open items of the same caveat.** A second reading of the corollaries for `treechk2` to `treechk5`, and a second reader for two statements about the checkers (Proposition T, Lemma 5), were still open on 19 November 2026. Audits of integer ranges exist for the programs behind the claims, each made by the agent that wrote the program or on its side, and read at least in part by a second agent; the parts that each reading names as not checked have no second reader.
11. **Records that cannot be completed.** For 70 runs of one claim (C11) no checker output of the time is stored; for 975 lines of another ((T178)) no record names the checker of the first pass. What exists instead is in caveat (xi), items (b) and (c), of the board. Two stored outputs were written by an earlier state of a source than the published one.
12. **Binaries.** A sha256 of the binary is on record for the engine of runs J and K, one further engine and three programs of the tree build; for the other programs a reader has to build from source. Outputs that stayed on the machines of the jobs (leaf files, the complete output of the first checker in the tree build) cannot be inspected any more; they can only be produced again.

**The paper is stage 11, of 10 December 2026, the version for this release.** It is stage 7 of 19 November 2026 with these changes, made in stages 8 to 11: the checks by a second agent of stages 7 to 10 worked in (their findings were all on sentences outside the statements and proofs); the state of the literature given with its dates (the announcement of 5 December 2026, F. Ruget's preprint); the release described (Section 10 and the end of Appendix J), with identifiers of sessions and of the project's folder taken out; the author line of the title page and the licence; and, in stage 11, the words for who did what: "the author of this paper" is the person on the title page, and an AI agent is called the writer of the paper or the author of its program, report or document. No numbered statement and no proof has been changed since stage 4: the agent that wrote the paper says so on the title page, and a second agent found the same by comparisons of its own for each stage from 5 to 11. Its report on stage 11, which also states what its reading of stage 10 found, is `artifacts/verification2/paper-stage11-check.md`; its report on stage 8 is not released (see "What differs" below). The title page names the author of the paper, who by the paper's own words "started and directed the project and has not verified the proofs". Section 10 of the paper quotes the counts of an earlier build of this package and says that a later build states its own; this build has 794 of the 797 files of the manifest, 375 of them changed, and 47 further documents that the paper cites (below). The list of 74 errata to the project's working documents is [paper/source-errata.md](paper/source-errata.md).

## Credit

- The game is due to **Lionel Levine**; it became public through a blog post of T. Khovanova (2011).
- The method is that of **J. Buhler, C. Freiling, R. Graham, J. Kariv, J. R. Roche, M. Tiefenbruck, C. Van Alten, D. Yeroshkin**, *On Levine's notorious hat puzzle*, Integers **21A** (2021), Paper A8 ([journal PDF](https://math.colgate.edu/~integers/graham8/graham8.pdf), [arXiv:1407.4711](https://arxiv.org/abs/1407.4711)): the matrix hint, the affine matrices, the bound $81/224$ (the best refereed bound), the lower bound $7/20$ and the conjecture $V_2 = 7/20$.
- **Earlier work of the owner of this repository**: [yangsong97/levine-hat-bounds](https://github.com/yangsong97/levine-hat-bounds), commit [`22a83421f4cdcb70a0ad3df4ee82145335772f37`](https://github.com/yangsong97/levine-hat-bounds/tree/22a83421f4cdcb70a0ad3df4ee82145335772f37) (November 2026, not peer reviewed): the averaging inequality over hyperplane restrictions, the symmetry group, $\max H_4 = 57/160$ and $\max H_5 \le 17/48$. The present work uses these, after an audit and after proving both values again with its own programs. That repository is linked, not copied; none of its files is in this repository.
- **F. Ruget**, *New bounds in Levine's hat game, and a substitution theorem*, HAL preprint [hal-05886729](https://hal.science/hal-05886729v1) (28 November 2026), confirms $\max H_4 = 57/160$ with an independently written program (by the reading of the project's literature agent; the program was not run here).
- S. Heilman and O. Tamuz ([arXiv:2503.09042](https://arxiv.org/abs/2503.09042)) proved $V_2 \le 0.37193$ without a computer, by a method not used here.

The paper's Section 11 gives the credit in full.

## What is in this repository

| Path | Content |
|---|---|
| `paper/hat-game-bound.pdf` | the paper, stage 11 |
| `paper/src/` | its LaTeX sources with the checks and notes of the writer of the paper (an agent), diffs between stages |
| `paper/*.md` | list of changes per stage, report of the writer of the paper, the **errata list** (`source-errata.md`), reformulations |
| `artifacts/` | the files behind the claims and the internal documents that the paper cites: 841 files, 243,597,037 bytes, under the paths that the paper's Appendix J uses (programs, run books, logs, lists, records, source documents of the statements, verifying reports) |
| `programs/` | the source files of the programs that Appendix J names, unpacked from the archives of `artifacts/` for reading, with `BUILD.tsv` (flags per program) and `build_all.py` |
| `status/` | the status board with row 46 (an extract: the board without its log) and the history of caveat (xi) |
| `checks/` | `small_checks.sh` (Part A of REPRODUCING.md), `check_quoted_hashes.py` |
| `release-records/` | what differs from the project's folder and from Appendix J, file by file; the scan for secrets; the tools that made this tree |
| `MANIFEST.sha256` | sha256 of every file of this tree |
| `LICENSE`, `LICENSE-CC-BY-4.0` | the two licences, see below |
| [REPRODUCING.md](REPRODUCING.md) | commands, expected outputs, machines and times |
| [AI-USE.md](AI-USE.md) | models, sessions, effort |

**Differences from the paper's Appendix J.** Appendix J has a manifest of 797 files with sizes and sha256 values *as they stood in the project's folder*, and a table (Section J.16) of the internal documents that the paper names, some of which are files of the manifest as well. This repository holds the files of both, and the later check reports that the paper cites (47 documents beyond the manifest; `release-records/ADDED-DOCUMENTS.txt`). It differs from the paper's lists in four ways, and in nothing else:

1. Machine and session identifiers (host names of the machines of the jobs, identifiers of sessions and of the project's folder) are replaced by placeholders `machine-xxxxxxxx` and `id-xxxxxxxx`; the same identifier gets the same placeholder everywhere. This changes 375 of the files (mostly one line `host=` in the logs of the runs), and with them their sha256. `release-records/FILES.tsv` gives, for every file, the sha256 of Appendix J and the sha256 here, and the number of replacements.
2. Left out: the copy of the earlier repository (`literature/yangsong97-levine-hat-bounds-22a8342.zip`; linked above instead), eight data files inside two archives that are byte-identical to files of that repository, three compiled Python files and one compiled binary inside archives, `literature/credit-and-review.md` (it contains a table of named researchers; the paper's Section 11 carries the credit), the log of the status board (`STATUS-log-continued.md`, and the log part of `STATUS.md`, of which `status/STATUS.md` is an extract), and one check report of the paper's stage 8 with its archive (parts of it are not written for a public reader; decision of the orchestrator of 10 December 2026). So a sentence of the paper that cites the credit document or an entry of that log cannot be checked from here. Session transcripts are not released. `release-records/LEFT-OUT.tsv` lists each file with its sha256.
3. Hash lists *inside* the archives (files named `SHA256SUMS` and the like) still give the values before the replacement.
4. For 2 of the documents of Section J.16 the project's folder holds a later state than the one whose sha256 the table prints (a later version of the document; for `literature/summary.md` the version written for this release). The present file is released; `FILES.tsv` marks each with "folder file differs from Appendix J" and gives both values.

`release-records/tools/verify_release.py` proves point 1 for anyone who has the original folder: it compares every file, member by member, and accepts only these replacements. The paper's PDF and its sources are the files of the project's folder, unchanged; Section 10 and the end of Appendix J of the paper describe these differences as well.

## Licence

Two licences, chosen by the owner on 10 December 2026. Which one applies to a file is decided by the kind of the file, wherever it stands in this tree, also inside the archives of `artifacts/`:

| Licence | Text | Applies to |
|---|---|---|
| **MIT** | [`LICENSE`](LICENSE) | **the programs**: every file whose name ends in `.cpp`, `.hpp`, `.h`, `.c`, `.py` or `.sh`, and every file named `Makefile`. These are the files of `programs/`, the scripts of `checks/` and of `release-records/tools/`, the programs under `paper/src/checks/` and `paper/src/patches/`, and the program files inside the archives of `artifacts/`. |
| **CC BY 4.0** | [`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0) | **everything else**: the paper (`paper/hat-game-bound.pdf`, its LaTeX sources and notes under `paper/src/`, the lists of changes and errata under `paper/`); `README.md`, `REPRODUCING.md`, `AI-USE.md`; `status/`; the reports and source documents of `artifacts/` (`.md`); and the data: lists, records, logs, run books, tables, manifests and certificates, in `artifacts/` (also inside its archives), `programs/BUILD.tsv`, `checks/QUOTED-HASHES.tsv`, `release-records/` and `MANIFEST.sha256`. |

The two licence files themselves are the texts of their publishers and are not covered by this table. Copyright line: Copyright (c) 2026 Yang Song. Attribution under CC BY 4.0: "Yang Song, with AI assistance (Factory Droid), *An upper bound for Levine's hat game with two players*", with a link to this repository. [AI-USE.md](AI-USE.md) says how the material was made.

Where the texts come from: `LICENSE` is the MIT text of the SPDX licence list (`https://raw.githubusercontent.com/spdx/license-list-data/main/text/MIT.txt`, fetched on 10 December 2026) with the copyright line filled in. `LICENSE-CC-BY-4.0` is the legal code published by Creative Commons at `https://creativecommons.org/licenses/by/4.0/legalcode.txt`, fetched on 10 December 2026 at 22:02 UTC and not changed (sha256 `9ba9550ad48438d0836ddab3da480b3b69ffa0aac7b7878b5a0039e7ab429411`).

The earlier repository linked above is not part of this tree and has no licence file.
