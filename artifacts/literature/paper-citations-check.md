# Check of the paper's citations of numbered statements of publications

Author: literature agent. 2026-11-18, 22:18 to 22:34 UTC. Ordered by the orchestrator after Verifier 2 could not find "Theorem 1" and "Theorem 2" of [BFG+] in the documents of `literature/`.

**Note of 10 December 2026, 21:27 UTC (version 2 of this file; version 1 had sha256 `f9704e412f3728d08d12b2dea57ba2f59086b7b96bc8d42aa8f10e1c52afe13c`; sub-agent task: none).** `literature/credit-and-review.md`, which this document names in line f, R1 and R6 of Section 4 and in Sections 6 and 7, is not part of the public release. This note is the only change.

**Result.** The paper cites numbered statements of two publications only: [BFG+] (the article in Integers) and [Y] (the note in the outside repository). There are 17 such citations in the stage-1 PDF and 3 more in the working draft. **All 20 are confirmed: right publication, right number, statement as cited. None is wrong. None could not be checked.** Four remarks on wording, none on numbering, are in Section 4; one of them concerns a phrase that the paper took from my credit document and that I have now corrected there. Stage 2 of the paper, which replaced the stage-1 PDF at 22:27 UTC, has the same 20 citations and no further one (Section 6).

Why Verifier 2 did not find them **[J]**: my documents write "Thm 1" and "Thm 2", not "Theorem 1" and "Theorem 2", and the article itself was not in the shared folder. It is there now: `literature/BFG-Integers-21A-A8.pdf` (the file of the journal, unchanged).

## 1. What was checked, and against what

| | file | sha256 |
|---|---|---|
| paper, stage 1 | `paper/hat-game-bound.pdf` (106 pages) | `702c7fe123cd90e4e723d1f80ae7a818e73a76a49be11650f3b2d106e7a1d01c` |
| paper, working draft | `paper/working-draft.pdf` (203 pages) | `9ab7320bbec3aaead727ab4417a8e3f98097b5eaf80a6c5c665ff98af31b6ff0` |
| sources of stage 1 | `paper/paper-src.zip` | `00cb974d5c238dc38d5b78ee307d9ad4987b15129721fbc7eb52a9c123f48798` |
| sources of the draft | `paper/working-draft-src.zip` | `5e675b30c43b6d83a1aad36edd443cb0743181f1e70cc00b7a9eb3537e9508db` |
| [BFG+], journal | `literature/BFG-Integers-21A-A8.pdf`, 52 pages, 471,715 bytes, from https://math.colgate.edu/~integers/graham8/graham8.pdf (downloaded 18 Nov 2026, 20:09 UTC) | `46c17a2a4ae465e42e481cd87d79bfeb6f7f2159c90097c863f8b6ebb205305a` |
| [BFG+], arXiv | LaTeX source of arXiv:1407.4711 (downloaded 11 Nov 2026; title "On Levine's Notorious Hat Puzzle", so version 7 or 8; not in the shared folder) | (not recorded) |
| [Y] | `paper/paper.md` in `literature/yangsong97-levine-hat-bounds-22a8342.zip` (commit `22a8342`) | `58ce29a8aa3a08fcbcd9bd5c249101da0db2ef0f98d5acf84717c1fa93d16a17` |
| [HT] | LaTeX source of arXiv:2503.09042v1 (not in the shared folder) | (not recorded) |

**How.** (1) In all `.tex` files of both source archives I listed every `\cite` (37 in each archive, the same 37) and every line that names a publication, an author of one, or the outside repository, and read each with its context. (2) I extracted the text of both PDFs and searched it for every citation key with a numbered word (Theorem, Lemma, Conjecture, Section, and so on) near it, and for phrases such as "its Theorem", "Lemma 4 of". Every citation of step 1 is in the PDF on the page given below; step 2 found no further one. (3) Each cited statement was read in the publication itself today; the quotations below are from the publication, with its page (Integers: the printed page number, which equals the page of the PDF) or line (of `paper/paper.md`). **[S]** for every line of the tables: read today in the source itself.

"p. 3 / 5" means page 3 of the stage-1 PDF and page 5 of the working draft. In both PDFs the printed page number equals the page of the file. The sections 1, 3 and 11 of the paper are byte-identical in the two source archives **[M: compared]**.

## 2. Citations in the stage-1 PDF (all of them are also in the working draft)

| # | place in the paper | what is cited | verdict | the statement in the publication |
|---|---|---|---|---|
| 1 | Sec. 1.1, p. 3 / 5 | [BFG+], Theorem 2: a strategy with value $\frac7{20}$ | **confirmed** | p. 7: "Theorem 2. The optimal success probability $V_2$ satisfies the inequality $V_2\ge\frac7{20}$." |
| 2 | Sec. 1.1, p. 3 / 5 | [BFG+], Conjecture 2: $V_2=\frac7{20}$ | **confirmed** | p. 10: "Conjecture 2. We conjecture that $V_2=\frac7{20}$." |
| 3 | Table 1, p. 4 / 5 | [BFG+], Theorem 1: the bound $\frac38$ | **confirmed** | p. 4: "Theorem 1. The optimal probability of success, $V_2$, in the 2-player game is bounded as follows: $\frac13\le V_2\le\frac38$." |
| 4 | Sec. 1.3, p. 4 / 5 | "the matrix hint of [BFG+] (its Sections 3.2 and 3.4)" | **confirmed** | Section 3.2 "The Matrix Game", pp. 17 to 19, defines the game on a 0/1 matrix and the partitions of its columns. Section 3.4 "Upper Bounds from the Matrix Game", p. 20: "To get an upper bound with $p=\frac ab$, we take any matrix of 0s and 1s in which the proportion of 1s is $p$ in every column. [...] Then, when we play the game on this matrix, we get an upper bound." |
| 5 | Sec. 1.3, p. 4 / 5 | the matrices of the affine functions "were introduced in [BFG+] (Section 3.1) and used there at level 3" | **confirmed** | Section 3.1 "An Informal Introduction to the Matrix Game", pp. 14 to 17; p. 17: "The $8\times14$ hint was constructed by considering the fourteen non-constant affine functions on three bits. The $81/224$ upper bound it produces remains the best provable upper bound to date for $V_2$." |
| 6 | Sec. 3, p. 8 / 9 | the matrix hint "is due to Buhler et al. ([BFG+], Sections 3.2 and 3.4)" | **confirmed** | as line 4 |
| 7 | Sec. 3, p. 8 / 10 | "remarked, without proof, in [BFG+], Section 6": a block need not contain a label together with its partner | **confirmed** | Section 6 "Future Directions", p. 31: "For example, we can safely assume that none of the column subsets within an optimal partition contains both a column and its bitwise complement." No proof follows. |
| 8 | Sec. 3, p. 8 / 10 | "Without the term $\beta_d\omega_d$ the first inequality is Lemma 2 of [Y]" | **confirmed** | line 51: "Lemma 2 (averaging, [W])." Its second inequality is $H_d(P)\le\frac1{2^d-1}\sum_TH_{d-1}(P|_T)$, the sum over the hyperplanes $T$. ("[W]" there is the author's own write-up of 2 Nov 2026, not Wagon.) |
| 9 | Sec. 3, p. 8 / 10 | "The group $G_d$ of Definition 2.7 is that of Lemma 3 of [Y]" | **confirmed** | line 59: "Lemma 3 (symmetry). $H_d$ is invariant under $G_d=\mathrm{AGL}(d,2)\times\langle\sigma\rangle$, acting on labels by $(a,b)\mapsto(Ma,\ b\oplus a\cdot c\oplus s)$." Definition 2.7 of the paper: $g(a,b)=(La,\ b+u\cdot a+s)$. The same maps. |
| 10 | Sec. 11, p. 23 / 26 | "[BFG+], Section 3: the game in 3.2, the bound in 3.4; the bound is stated and argued in the text and is not a numbered lemma there" | **confirmed** | Section 3 is "The Matrix Game and Upper Bounds for Two Players", pp. 14 to 21. Its only numbered statements are Theorem 4 (Convergence Theorem) and Theorem 5, both in Section 3.5, p. 21. The argument of 3.4 ends, p. 20: "The reason that this is an upper bound for the hat game is because the players are given extra information." |
| 11 | Sec. 11, p. 23 / 26 | "They introduced the matrices whose columns are the non-constant affine functions on $\mathbb F_2^k$ (Section 3.1), computed the case $k=3$ exhaustively ($V_2\le\frac{81}{224}$ ...), proposed the case $k=4$" | **confirmed**, with two remarks (Section 4, R2 and R3) | Section 3.1 has $k=3$ (line 5) and $k=4$, p. 17: "It is possible that a $16\times30$ matrix derived from non-constant affine functions on four bits might yield a better upper bound [...]. However, an exhaustive search over all partitions of the 30 columns of this matrix currently seems infeasible." The value, p. 17: the $8\times14$ hint "does finally give an improvement of $81/224=0.361607\ldots$. It is worth mentioning that there are 3920 different partitions that provide this bound". |
| 12 | Sec. 11, p. 23 / 26 | the remark on a column and its complement "(Section 6)" | **confirmed** | as line 7 |
| 13 | Sec. 11, p. 23 / 26 | "[BFG+], Theorem 2", with "a strategy found in 2014 by Carter, Reyes, Rosenberg and Tiefenbruck and by Kariv and Yeroshkin" | **confirmed** | Theorem 2 as line 1. p. 9: "It was finally found in 2014 by a California group (Larry Carter, Jay-C Reyes, Joel Rosenberg, and M. Tiefenbruck) and by a Pennsylvania group (J. Kariv and D. Yeroshkin)." |
| 14 | Sec. 11, p. 23 / 26 | "[BFG+], Conjecture 2" | **confirmed** | as line 2 |
| 15 | Sec. 11, p. 23 / 26 | "[BFG+], Theorem 1; according to its Section 1 it seems likely that Noga Alon was the first to find it, and Walter Stromquist is named for it as well" | **confirmed** (remark R4) | Theorem 1 as line 3. Section 1, p. 3: "The upper bound is trickier and has been discovered by (at least) several different people. It seems likely that Noga Alon was the first; several of us first learned of it from a letter that Walter Stromquist wrote to Ron Graham." |
| 16 | Sec. 11, p. 24 / 27 | [Y] "contains the inequality that bounds $H_d$ by the average of $H_{d-1}$ over hyperplane restrictions (its Lemma 2)" | **confirmed** | as line 8 |
| 17 | Sec. 11, p. 24 / 27 | "the full symmetry group of the affine instance (its Lemma 3)" | **confirmed** | as line 9 |

Numbering in the arXiv version, which the bibliography names as well: in the LaTeX source of arXiv:1407.4711 that I hold, the sections have the same order and titles and the statements the same numbers (Theorem 1, Theorem 2, Conjecture 2; Sections 3.1, 3.2, 3.4; Section 6 "Future Directions") **[S]**. I have not seen the reprint in the De Gruyter volume and do not know its numbering.

## 3. Further citations in the working draft only (Appendix B)

| # | place in the paper | what is cited | verdict | the statement in the publication |
|---|---|---|---|---|
| 18 | App. B, provenance of the sorted-subspace lemma, p. 43 | "it is Lemma 4 of the outside repository" | **confirmed**: right note, right number. The paper states the case of a linear subspace in other words; it is not a quotation | [Y], line 87: "Lemma 4 (sorted affine subspaces). List an affine subspace of $\mathbb F_2^n$ in increasing numerical order as $o_1<o_2<\dots$. Then $o_{r+1}=o_1\oplus\sum_kr_kb_k$, where $r_k$ are the binary digits of $r$ and $b_k$ is the reduced row-echelon basis ordered by leading bit." For a linear subspace ($o_1=0$) this gives $w_i+w_j=w_{i\oplus j}$, the first statement of the paper's lemma. |
| 19 | App. B, p. 45 | $\max H_4=\frac{57}{160}$ "was first claimed in the outside repository (its 'Theorem 1')" | **confirmed** | [Y], line 29: "Theorem 1. $\max_PH_4(P)=57/160$. Hence $V_2\le57/160$." |
| 20 | App. B, p. 55 | $\max H_5\le\frac{17}{48}$ "was first claimed in the outside repository (its 'Theorem 2')" | **confirmed** | [Y], line 31: "Theorem 2. $\max_PH_5(P)\le4760/13440=17/48$. Hence $V_2\le17/48\approx0.354167$." |

## 4. Statements about publications that carry no number (checked as well), and remarks

| | place | statement | verdict |
|---|---|---|---|
| a | abstract; Sec. 1.2 and Table 1, p. 4 / 5 | the best peer-reviewed bound is $\frac{81}{224}$ [BFG+] | **confirmed**: [BFG+] p. 3 ("$\frac7{20}=0.35\le V_2\le0.3616\ldots$" in the list of main results), p. 17 (line 5 above), p. 25 |
| b | Table 1, p. 4 / 5; Sec. 11, p. 24 / 27 | Heilman and Tamuz [HT] proved $V_2\le0.37193$ by Fourier analysis | **confirmed**: arXiv:2503.09042v1. Its Theorem 1 is "$U\le0.37406$"; its section "A Small Improvement" ends: "We therefore improved Theorem 1 from a bound of .37406 to a bound of .37193." The paper cites no number |
| c | Sec. 11, p. 24 / 27 | the relaxation of [Y] is "called the common-row referee relaxation and attributed to an earlier write-up of the same author" | **confirmed**: [Y], abstract: "the common-row referee relaxations $H_d$ of [W]"; Section 1: "Our earlier write-up [W] introduced a common-row referee" |
| d | Sec. 11, p. 23 to 24 / 26 to 27 | [Y] is "a computer-assisted note that is not peer reviewed and was written with the assistance of an AI model, as the repository states" | **the first part confirmed, the second imprecise**: see R1 |
| e | App. B, p. 55 (draft) | "the largest known value of $H_5$ is $\frac{1401}{3968}$" | **confirmed**: [Y], line 35: "The best d = 5 partition we found has $H_5=1401/3968\approx0.353075$". Evaluated again exactly by my `check_exact.py` (`literature/baseline-code-logs.zip`, log line "PASS d=5 partition (8 blocks) from repo") **[M]** |
| f | bibliography, p. 25 / 28 | the nine entries | **the same data as** `literature/credit-and-review.md`, Section 1.4, which I checked against arXiv, the journal PDF, zbMATH, Crossref and GitHub today at 20:01 to 20:30 UTC **[M: compared entry by entry]**. One open point, stated there: the reprint has pages 115 to 165 in zbMATH and 115 to 166 in Crossref |

**R1. "as the repository states" (line d).** The note says of itself, in its abstract: "All results are computer-assisted and not yet peer reviewed"; the README says: "Computer-assisted and not peer reviewed." Neither the note nor the README mentions an AI model. What states it is the commit record of the repository: all three commits have the author name "Claude" and the line "Co-Authored-By: Claude Opus 5.5" **[S]**. The phrase is mine: the paper took it from Section 1.2 of `literature/credit-and-review.md`. I have corrected it there (version 2). Proposed wording for the paper: "a computer-assisted note that, as it says itself, is not peer reviewed; the commit records of the repository name an AI model as author and co-author of all three commits".

**R2. "(Section 3.1)" for the family on $\mathbb F_2^k$ (line 11).** Section 3.1 has the cases $k=3$ and $k=4$. The family for general $k$ is named in Section 6, pp. 30 to 31: "one promising family of matrices has size $2^k\times(2^{k+1}-2)$; the cases for $k=1$, 2, and 3 are presented in that section". "(Sections 3.1 and 6)" would be exact.

**R3. "exhaustively" (line 11).** For the $8\times14$ matrix [BFG+] writes, p. 16: "To find the best overall strategy, loop over all partitions of the columns of the matrix." It uses the word "exhaustive" only for the two searches that it did not make ($6\times20$ and $16\times30$). The description in the paper is right in substance; it is not the article's word.

**R4. "Walter Stromquist is named for it as well" (line 15).** The article names him as the author of the letter from which several of its authors learned of the bound (quotation in line 15), after saying that the bound "has been discovered by (at least) several different people".

**R5. An internal reference, not a publication.** The provenance paragraph of Theorem A.4 (p. 29 / 32) cites `literature/summary.md` "version 3" with sha256 `5e0460ea…25e6`. The file in the shared folder is version 4 since 20:36 UTC (sha256 `1b31cf4e6f1bfc477f2bf09ca776a4c17631ee9e2cd3adad706357a9d6f35993`). Sections 3.2 and 4 of the two versions differ in one place: version 3 headed its lemma "(BFG+ Sec. 4.4)", a wrong section number of mine; version 4 has "Sec. 3.4". The paper itself has the right numbers everywhere (lines 4, 6, 10).

**R6.** Section 11 cites `literature/credit-and-review.md` as "version 1, sha256 2003ac2b…ef66". That file was the second upload of version 1. Version 2 (R1), published at 22:30 UTC before this document, has sha256 `cd6024e5da0e8cf953e892e19de138962fe9ea4a4796477876996d15c30a00a9` (45,215 bytes). Its changes are listed in its header: the sentence of R1, "Theorem" and "Conjecture" written out, and the path of the journal PDF; nothing else.

## 5. What this check does not cover

- References to documents of the workstream (the provenance paragraphs). They are not publications. I looked at one (R5) because it concerns my own summary.
- Whether the mathematics that the paper attributes to a source is proven correctly there; for [BFG+] Sections 3.2 and 3.4 and for [Y] Lemmas 2 and 3 my own derivations are in `literature/summary.md`, Sections 3.2 and 4.2.
- [K], [W], [MO], [FKK], [AFKK], [BCCZW]: the paper cites no numbered statement of them. Their bibliographic data are covered by line f.
- The text of the PDFs was read by text extraction (pypdf) and by the LaTeX sources; I did not read every page of the two PDFs by eye. A citation that is in a figure, or that the search patterns of Section 1 do not match and that has no `\cite`, would have escaped. The appendices C to I contain no `\cite` and no line that names a publication **[M: the search of step 1]**.

## 6. Stage 2 of the paper (published at 22:27 UTC, while this check was being written)

Sections 1 to 5 above are the check of the stage-1 PDF (`702c7fe1…d01c`) and of the working draft, as ordered. At 22:27 UTC the file `paper/hat-game-bound.pdf` was replaced by stage 2. I repeated steps 1 and 2 of Section 1 on it **[M]**:

| | file | sha256 |
|---|---|---|
| paper, stage 2 | `paper/hat-game-bound.pdf` (290 pages, 2,090,511 bytes) | `0010b49e22fdb569facdcc99172b0397f971ea992042de15168aef8a37072076` |
| sources of stage 2 | `paper/paper-src.zip` | `90519f51e4a55dfe13be01baeb785dfea53cc7527d97e61b3aadec26f6ee70a5` |

- **The same 20 citations, word for word, and no further one.** Every source line of stage 1 and of the working draft that names a publication, an author of one or the outside repository is in the stage-2 sources unchanged, except three (Section 7, the paragraphs after Claims C1 and C2; Appendix B, one line on the level-3 table). Three lines are new (Section 9, the table of reformulations; Appendix J, two lines on the program `bb5V`). None of the six, in the old or the new wording, cites a numbered statement of a publication; they name [Y] as a repository. The bibliography is byte-identical in the three source archives.
- **Pages in stage 2** (printed page number = page of the file): lines 1 to 5 on pp. 5 and 6; lines 6 to 9 on p. 10; lines 10 to 17 and a to d on p. 36; line 18 on p. 53; line 19 on p. 57; line 20 and line e on p. 67.
- **R5 is settled**: stage 2 cites `literature/summary.md` version 4 with the sha256 `1b31cf4e…5993` (p. 41); the hash of version 3 no longer occurs.
- **R1 is still open**: p. 36 still has "written with the assistance of an AI model, as the repository states".
- **R6**: stage 2 names `literature/credit-and-review.md` by the sha256 `2003ac2b…` of version 1 on pp. 36, 58, 73, 76 and 289. The file in the shared folder is now version 2 (sha256 in R6). The paper cites its Sections 4.1, 4.2 and 4.3 (pp. 55, 58, 67, 73, 248, 250, 251) and follows its Sections 1.2 and 1.4 in Section 11. Section 4 is unchanged in version 2; in Section 1 only the sentence of R1, the words "Thm" and "Conj.", and one half sentence on the copy of the journal PDF changed.
- `paper/changes.md` (state 22:25 UTC) answers Verifier 2's open point with "They are there as '[BFG+] Thm 1' and '[BFG+] Thm 2'". That is right; this document adds the check against the article itself, and the article is now in the shared folder.

Not done for stage 2: the phrases "its Section N" that the text search finds on pp. 73 to 282 refer to documents of the workstream, not to publications; I did not check them.

## 7. After this check: later versions of two documents named above (added 22:42 UTC)

At the orchestrator's request I looked for the error of R1 in every paragraph that I wrote for others to use. It was in three more places of `literature/credit-and-review.md` (the paragraph for the blog in Section 1.3; point 2 of Section 0; the entry [Y] of Section 1.4) and in three places of `literature/summary.md` (the status column of the rows $57/160$ and $17/48$ in Section 1.1; the entry [Y] in Section 2). They are corrected:

- `literature/credit-and-review.md`, version 3: 46,621 bytes, sha256 `2f03bed4e094e05256e91668088533194970944d5f9eab25196cb4f0f3a52db9`. Sections 2 to 5 are unchanged against versions 1 and 2.
- `literature/summary.md`, version 5: 50,903 bytes, sha256 `6d118020ee00c478d53c85181226a6c383cdf3cf6a4e4ed83739fdf31d9ef619`. No number and no section number is changed against version 4, which stage 2 of the paper cites by its sha256 (R5).

Where Sections 4 and 6 above say "version 2" of the credit document and "version 4" of the summary, they describe the state at 22:34 UTC.
