# Changes of the paper, stage 1 to stage 3 (Sections 1 to 6 of the record of changes)

Owner: reductions agent. State: 22:26 UTC, 2026-12-10, by the machine clock of the reductions agent. This document holds Sections 1 to 6 of the record of the changes of the paper, on stages 1 to 3 (18 November 2026). Until stage 9 they were the first part of `paper/changes.md`. Since stage 10 they are a document of their own, because with its Section 13 the whole record has more than 256 KiB, the most that the folder of the project takes for a text document; `paper/changes.md` has Sections 7 to 13, on stages 4 to 10, and the numbers of the sections are kept. The text of the six sections is the text of stage 9, with one exception: the sha256 values in the headings of the appendices in Sections 3 and 6 are, as at every stage, those of the source files of the present stage. In these sections "the author of the paper" means the reductions agent, the AI agent that wrote the paper; since stage 10 the paper names a person as its author and calls that agent the writer of the paper. The sections list the changes of the parts of the paper that had been published in stage 1, and the changes that the parts released in stage 2 went through after their first reading. In the text below "this file" is the record as a whole. Sections 1 to 5 describe stage 2 (22:27 UTC: `paper/hat-game-bound.pdf` 0010b49e...2076, `paper/paper-src.zip` 90519f51...70a5); Section 6 describes stage 3. "Stage 1" is `paper/hat-game-bound.pdf` of 20:49 UTC (sha256 702c7fe1...1d01c) with `paper/paper-src.zip` (00cb974d...8798); the "working draft" is `paper/working-draft.pdf` of 21:10 UTC (9ab7320b...6ff0) with `paper/working-draft-src.zip` (5e675b30...08db). Unified diffs of every file named here are in the directory `diffs/` of `paper/paper-src.zip`.

## 1. Parts released in stage 1 that were changed

Released in stage 1: Sections 1 to 3 and Appendix A. Section 3 and the preamble are unchanged (byte for byte). In Appendix A every statement and every proof is unchanged; the changes are in one remark and in four provenance paragraphs. Verifier 2 has checked stage 1 (`verification2/paper-stage1-check.md`, sha256 ffdc40f81888a7792db0c2655c369b94b58737c12c61e8d6ae53327c1a50e336): Appendix A verified as proofs, no error and no gap in a statement or a proof, ten findings on wording, references and outdated status. The last column names the finding where a change answers one.

| place | stage 1 | stage 2 | why |
|---|---|---|---|
| Section 1, overview, paragraph "Level 6" | "for each class node a certificate ... bounds $H_6$ on all its completions, or shows that the completions above a threshold are of one explicit type"; "$K_6\le M_6$ always" | "certificates ... bound $H_6$ on its pair-free completions, or show that the pair-free completions above a threshold are of one explicit type", with a sentence in brackets on the class nodes with free labels; "$K_6\le M_6$ for every pair-free partition of level 6" | Finding 5 of Verifier 2: a certificate tree bounds $H_6$ on the pair-free completions of its root. The statements of Sections 5 and 7 and of the appendices had this form already. |
| Section 1, last paragraph of the overview (the size of the computations) | "the certificates at level 6 have 11,439,961 leaves in the main family" | "the 1,306 certificate trees at level 6 that stand behind the final bound (Claim C12) have 217,660 inner nodes and 11,440,644 leaves" | Finding 6 of Verifier 2 ("the main family" is not defined), and: 11,439,961 is the number of leaves with a certificate of rule (D) only; the trees also have 681 leaves of rule (P) with a bound and 2 exempt leaves (`designs/paper-trees.md`, Section 3.3). No statement depends on the number. |
| Section 2, definition of "2-blind for a plane with a top" (top-blind) | "there are three different blocks of $P$ such that, for each pair of $t$, all labels of the two classes of the pair lie in one of the three blocks, and different pairs lie in different blocks" | the two conditions (i) "for each of the six classes, all labels of the class lie in one block" and (ii) "two classes lie in the same block if and only if they form a pair of $t$", followed by a sentence that says what this means and that nothing is required of the sub-labels | The same property, in the form of Section 4.9 of the addenda, as `structure/paper-kinds.md` proposes (Part A.2, Part C2). The words of stage 1 could be read in more than one way. |
| Section 2, definition of a node | (no such sentence) | "A direction is free in $N$ if both of its labels are unplaced, and half placed if exactly one of them is placed." | The two words are used in Lemma A.5 (d) and in Appendices B, C, E, F1, G; they were defined only where they were used. |
| Section 2, definition of nodes with free labels | "Some nodes of level 6 (the class nodes of Theorems D, E and F that have a member of kind D) come with one or two distinguished unplaced labels ..." | "Some nodes of level 6 (the nodes of the cases of Theorems D, E and F that have a member of kind D, and among them the class nodes of these theorems) ..."; two new sentences: in the class nodes the direction of a free label is half placed and every other direction is fully placed or free (computed; Appendices F1, F2); the words "free label" are used in this sense only | Appendix F1 uses the words for the node of every case, not only for the class nodes (finding of its reader). The computed fact is needed where the paper says that Lemma A.5 (d) does not apply to these nodes. |
| Appendix A, Remark A.6 | "For such a node the proof of (d) does not apply as it stands"; a mark [GAP 1]: a part of the paper that applies (d) to a node with a half placed direction "needs a separate argument; the sources of this appendix contain none" | "does not apply"; a new paragraph "Without the first property the statement of (d) is false", with a node of level 6 (ten blocks, one half placed direction) and the exact values of its eleven completions (4460 against at most 71255/16 on the pair-free ones); a new last paragraph: an application of (d) to such a node "would be wrong and not merely unproven", and the four places where the paper applies (d). The mark [GAP 1] is removed | The counterexamples of Verifier 2 (`verification2/S0-hypothesis-check.md`), which arrived after stage 1. The statement of Lemma A.5 (d) and its proof are unchanged; Verifier 2 read them in the version of stage 1 and finds the statement right and the proof complete. |
| Appendix A, provenance paragraph of Lemma A.5 | Lemma S0 verified in "Section 2" of `verification2/structure-theorem-check.md`; `d6-light.md` "version 7"; ends with the report on Lemma S0 | "Section 1 (its item A, the proofs)"; `d6-light.md` "head line Version 7, by its own change note version 8"; adds: that report is on version 2 of the addenda and the lemma is the same byte for byte in version 10; the report of Verifier 2 on the hypothesis, with what it finds; who computed the example again | Findings 3 and 8 of Verifier 2; the report on the hypothesis. |
| Appendix A, provenance paragraph of Theorem A.4 | `literature/summary.md` "version 3", sha256 5e0460ea...25e6 | "version 4", sha256 1b31cf4e...5993 | Finding 4 of Verifier 2. The sections cited have the same numbers in version 4. |
| Appendix A, provenance paragraphs of Lemma A.15 and Lemma A.17 | "the head line of version 7 says that Sections 1 to 4 are unchanged since ..."; "the head of version 2 says that no statement and no proof was changed" | Verifier 2's comparison, word by word, of the text that its report read with the present text (220 words, respectively 310 words, identical); `d6-light.md` named as "head line Version 7, by its own change note version 8" | Finding 8 of Verifier 2. |
| Title page, box "State of this draft" | stage 1 | stage 2 | |

### The ten findings of Verifier 2 on stage 1, and where each is answered

| no. | finding | answered |
|---|---|---|
| 1 | front note and Section 9.1 said that every proof and every computation was checked by a second agent | Both sentences are replaced: the front note says that the statements for which this is not so are listed in Section 9.6; Section 9.1 says what the second agent did, and that some statements have no report of their own. |
| 2 | Remark A.6 and Section 9.4: the node form without the hypothesis is false; the check is done | Remark A.6 (row above); Section 9.5, first paragraph, with a table of every place where a bound passes from pair-free completions to all. |
| 3 | provenance of Lemma A.5: Section 1 of the report, not Section 2 | row above |
| 4 | provenance of Theorem A.4: `literature/summary.md` is version 4 | row above |
| 5 | Section 1: "on all its completions", "always" | row above |
| 6 | Section 1: "11,439,961 leaves in the main family" | row above |
| 7 | Section 9.3: "eight caveats"; row 46 has eleven | Section 9.3 lists eleven; caveat (xi) is quoted in its first sentence and its list of open points from `STATUS.md`, version 338, and item 7 of Section 9.2 gives its content; Section 9.1 says which of the two checkers carries the exactness. |
| 8 | `d6-light.md` is version 8; the comparison of versions | Section 9.5, second paragraph, and the provenance paragraphs of Lemmas A.5, A.15, A.17 (rows above). |
| 9 | Section 9.1, "three separately written sets of programs, which agree on every line" | Section 9.1 and Claim C6 now say what was compared with what (kinds: two comparisons with the structure agent's; exact values: two recomputations against the record). |
| 10 | Section 9.2, the half sentence on the 25 roots | reworded: for the other 1,281 roots no second generator has produced a tree. |
| (not checked) | "Theorem 1" and "Theorem 2" of [BFG+] not found in the literature agent's documents | They are there as "[BFG+] Thm 1" and "[BFG+] Thm 2" (`literature/summary.md`, version 4, Section 1.1, rows of $3/8$ and $7/20$; `literature/credit-and-review.md`, Section 4.1), and the head of version 4 says that the numbers of Theorems 1 and 2 and of Conjecture 2 were checked against the published PDF. No change. |

## 2. Sections 4 to 6, released in stage 2: changes against the working draft

| place | working draft | stage 2 | why |
|---|---|---|---|
| Section 4, definition of (CERT$'_f$) | "a finite set $\mathcal R$ of pair-free partitions of level 5" | "..., each with $K_5(R)>f$" | The clause of the source (addenda, Section 4.9) had been lost (finding of the reader of Appendix H). No proof uses it. Claims C6 and C7 state it for the records. |
| Section 5, first paragraph on certificate trees | the statement about the completions of a class node, for all class nodes alike; "proven by a certificate tree with root $N$" | adds the form for class nodes with free labels (only the pair-free completions in which no free label lies in its home block); "proven by certificate trees: by a tree with the root $N$ or, for a class node with free labels, by trees whose roots are the children of $N$ under rule (L)" | The sentence was too wide for the 178 + 6 + 12 class nodes with free labels (finding of the reader of Appendix H). |
| Section 5, list of the trees | "217,660 inner nodes and 11,439,961 leaves in all" | "217,660 inner nodes and 11,440,644 leaves in all (11,439,961 leaves with a certificate of rule (D), 681 leaves of rule (P) with a bound, and 2 exempt leaves)" | As in Section 1. |
| Section 6, after Theorem W2$_7$ | the proof uses Claims C2, C1 and C10 | adds "three small computations that belong to Claim C9" (the hypothesis (R2) of the plane bound at 32 reference nodes of level 7 and of level 6; the four classes of the nodes of type B) | These computations are used in the proof of Appendix I and had no claim; Claim C9 was widened for them. |

## 3. Appendices D, E, H, I, released in stage 2: changes after their first reading

Each appendix was read against its internal sources by a reader (a sub-agent of the author of the paper; a pre-check, not a verification by a second agent of the project). The reviews are published as `paper/reviews.zip`. The lists below are those of the writers who made the repairs.

### Appendix D (`aD-topblind.tex`, sha256 fc1942e1704410f053845dd45409100b7b6a5c2c20ff6fc3efb57432b9b31590)

**GAP 1** (the search of the program cuts prefixes; the rule was neither stated nor proven). Step (E1) now describes the search over prefixes and states the test exactly. New Lemma D.13 proves in three parts that an abandoned prefix has no canonical completion, that a complete string is abandoned exactly if it is not canonical, and hence that the list of (E1) is $\mathcal P_{\mathrm{can}}$. I checked the wording against the function `check` of `omres.cpp` by reading it and by check 7 of list (e). Part (a) of Section D.6 cites the lemma. Part (b) now says in so many words: the soundness of the cut is not part of the assumption; what remains part of it is that the function `check` carries out the test as stated. Part (c) says what the two documents give as evidence on this point (Verifier 2 counts the canonical partitions by the full test on all 65,766,991 partitions, without cut, and gets the same 27,329 and the same counts on all 1,940 lines). Marked [R D.11].

**GAP 2** (the limit of check 3 was dropped). Check 3 in Section D.6 (c) now has a sentence "Limit", with the sentence of the source quoted. Check 4 says "one example for each value pair". A new bullet in "What this does not cover" states the limit. A new paragraph "The evidence for the row $\frac{29}{16}$" states exactly what the two documents give for the statement (11): the whole table computed twice in full by two programs, and comparisons with the definition on samples only; it names the two checks that do not reach the row. The 40 levels are not listed in the source, so the text does not say where they end (observation 9 of list (b)).

**Item 3 of the instructions, MINOR 1 and 2.** "the first three columns of the seven rows of Table 1 ... (the table of the report has no column for $13440H_5$)". "against Section 4.9" (not 4.0 and 4.9); also "the same statement" for the conclusion of the report, which are its words.

**UNCLEAR 1** (which statements are outputs of (E1) to (E4)). A paragraph before the Computation and a sentence in D.6 (a): the first sentence of statement (1) is Remark D.14 and needs no program; its second sentence is the length of the list of (E1); (2) is the number of the sets of (E2); (3) to (5) are read from the table of (E4). Statement (1) itself now says "(Remark D.14; this number needs no program)". The remark was moved before the Computation and gives the recursion for the Bell numbers and the sum term by term. The stabiliser count is not made a step of the enumeration; it stays in the evidence (check 1), marked as taken from the program text.

**UNCLEAR 2** (last sentence of Remark D.17, now D.19). The sentence "For example ..." is replaced: "If in addition $13440H_6(P_6)\le4725$, this gives $K_6(P_6)\le\frac{14058613}{2976}$. This number is the threshold $\theta_T^{(6)}$ in Proposition S8E-b, and it is the constant $M_6$ of Corollary `cor:MAX6`. The remark does not prove a bound for $K_6$ ...". Compared with `aH-level6.tex`: $\theta_T^{(6)}$ is defined in `prop:S8Eb`, $M_6$ is the bound of `cor:MAX6`; the corollary is used as stated in the proof of `prop:S9a` (Step 2) and in the contrapositive form in the proof of `prop:S8Eb` (case (b)). The remark says only this. Marked [R D.10].

**Item 5 of the instructions** (the hypothesis "pair-free" cannot be dropped). Checked from the definition at level 5 with my own script (list (e), check 8): the example holds. New Remark D.18 after Corollary O3, marked as not a statement of a source, not used in any proof, found by the reader and computed by the reader and by me. Listed under (c).

**MINOR findings.**

1. Followed (see above).
2. Followed (see above).
3. Followed: the first sentence of the appendix says "need not be listed" and cites, next to Lemma TB and Proposition TB1, Corollary `cor:C:cert` (a) of Appendix C for "records no top-blind partition".
4. Followed: "rational" dropped; $\theta$ is a real number in the Computation and in the proof of the corollary.
5. Followed: the provenance paragraph after the Computation has a second part for Lemma D.11, the formulas (9), (10), Definition D.12, the steps (E1) to (E4), Lemma D.13 and Remark D.14.
6. **Not followed, other files.** `s8-chain.tex` and `s7-claims.tex` are not mine. For the editor: write `Computation~\ref{prop:O2}`.
7. Followed for my part: the arithmetic of Remark D.19 has the mark [R D.10]; R10 and R11 are in list (a). **Not followed:** `reformulations.md` is the editor's file; the eleven entries for Appendix D are in list (a) of these notes.
8. Followed: the two sentences are marked "(Remarks of this paper. ...)"; the first paragraph of part (c) announces these marks.
9. Followed: "canonical partitions (in the report: orbit minima)"; "an earlier run of the level-5 search in list mode (Appendix C)".
10. Followed: a remark of this paper says why the sum over the patterns that contain $S$ suffices.
11. Followed for the clashes inside the appendix: $\beta_B\to\iota_\Lambda$ and $B\to\Lambda$; summation variable $n\to\nu$ and "with 62 labels", "with 14 labels" instead of $n=62$, $n=14$; threshold $t\to\theta$; normal of level 3 in Lemma D.11 $t\to w$; direction of level 3 $c\to a'$; point of $\mathbb F_2^3$ in Lemma D.11 $c\to x$; sets of block numbers $y\to J$; points of $\mathbb F_2^3$ are $x$, $x'$; $\mathrm w\to\varpi$, $\varkappa\to\zeta$; $E_P,E,\Omega_3,\mathsf W\to I_1,I_2,I_3,I_4$; the level-6 partition of Remark D.19 is $P_6$, and "from here on" is limited to Sections D.4 to D.7; "8 translation vectors" instead of "8 vectors $u$"; Definition D.3 says that the letters $e_3$, $\omega_3$ are those of Definition D.1 and that Lemma D.4 justifies this. A sentence in D.1 fixes the letters $u,v,p,w,t,\theta,N$. **Kept, with the reason:** $N$ for the sub-directions (letter of the source; nodes do not occur in the appendix, and the text says so); $c_i$ for the characters of a string (letter of the source and of the program); $B_m$ for the Bell numbers (standard; the bijection is now $\Lambda$); $W$ for a subspace and $w_T$ for the weight of the paper (it occurs in Remark D.19 only, and the text says so); $k$, $j$, $s$, $i$, $r$ as local counters.
12. Followed: one sentence in D.4 on why different triples $(L,q,s)$ give different maps.
13. Followed: "Together, if $z$ is not constant, then"; "The three pairs are attained. By Computation ..."; "of a plane for which $Q$ is 2-blind with a top".
14. **Not followed, other file** (`s7-claims.tex`, Claim `C:O3`). For the editor: the sentence to copy is the paragraph "The evidence for the row $\frac{29}{16}$" of Section D.6 (c); its content is in my final message.

**Small steps named by the review without a finding number.** Added: why $\mathrm{osc}(h^w_V)\le\mathrm{osc}(h_V)$; "(because $\tau_w\ne(0,0)$)"; why every orbit has exactly one canonical partition. Added from the report, as the review suggests: Verifier 2's test of top-blindness finds all 25,804 built partitions top-blind.

**Further changes that no finding asked for.** (1) Section D.6 has a new part (d), "Checks made for this paper": the re-run of the enumeration by the reader and my checks 5 and 7. It is separated from the evidence of the two documents and says that these checks have not been verified by a further agent. The editor may remove it. (2) Table 3 has a second part with five files of the working folder (the review, two of its scripts, my two check files). (3) The class direction that represents a coset in Step 5 of the proof of Theorem O is $\hat a_\tau$ (it was $a'_\tau$, which would clash with the new $a'$). (4) In Lemma D.6 and elsewhere nothing changed in content; the proof of Theorem O is unchanged except for the letters.

### Appendix E (`aE-twotop.tex`, sha256 e2383a6c4615c14860787d6dc8c7256fe1c20946646f6b7e96daedfe42a2219e)

| finding | what was done |
|---|---|
| GAP 1 (a) "no pair" for nu_B, nu_T | Paragraphs "Two properties of the nodes nu_B" and "... nu_T" (R17, R20). The reviewer's proposed arguments are correct; I wrote one uniform argument instead (on each side the three pairs of the top lie in three different blocks, complementary classes lie in different pairs), because it also covers the blocks that contain labels of both sides (X_1, X_2 and the united Z_0 = Z_1; X_0, X_1 and the united Z_0 = Z_1 for nu_T) without a separate case. Checked by program on all 384 + 128 nodes. |
| GAP 1 (b) no half-placed direction at mu, nu_B, nu_T | One sentence after Definition `def:E:mu` (R16); first sentence of each of the two paragraphs (R17, R20). |
| GAP 2 group | Proof added in Lemma `lem:E:pattern` (b) (R18); Proposition R3 (b) unchanged in statement, its proof cites the group property. |
| UNCLEAR 1 | (a) Theorem R: hypothesis in the statement, two uses named in the proof (R15). (b) Lemma `lem:E:pf`: both hypotheses, proof = `lem:pairfree` (d) (R4). (c) recalled Theorem `thm:five` and trees: "node without half-placed directions". (d) convention sentence worded with Definition `def:node` (R1). (e) four places name both hypotheses and where they are shown: Proposition R3 (a) class (ii), Proposition R4, Propositions R3', R4'. |
| UNCLEAR 2 | Assumption (b) worded for both kinds of computation. |
| UNCLEAR 3 | Controls attributed to `treechk` (R3, R4) and `treechk5` (R3', R4') separately, with the reference of the report to `theorem-D-check.md` and to Appendix G, Section `sec:G:checkers`. |
| UNCLEAR 4 | Provenance of Computation `comp:E:R2` rewritten (see (b), point 3). |
| MINOR 1 | (C1), (C2) are cited from Definition `def:G:cert` (three places); the bound is "called B_D in Appendix G and written beta here". |
| MINOR 2 | "never both into one block; two new blocks are two different blocks". |
| MINOR 3, 5 | Paragraph "Local notation" rewritten. |
| MINOR 4 | `lem:pairfree` (b) after Theorem R; `lem:pairfree` (d) in `lem:E:pf`. |
| MINOR 6 | Provenance of `lem:E:pattern`: item 2 of Verifier 2's report for the maps; the assertion on (a & 7, b) attributed to the designs agent's report, Section 2. |
| MINOR 7 | "its own direct bounds ... (best of 32 rounds: ...)". |
| MINOR 8 | Remark `rem:E:classi` (R19), "computed and not used". |
| MINOR 9 | Sentence in Definition `def:E:nuB`; Proposition R3 (c) names M, s' and phi. |
| MINOR 10 | Proof of Theorem W2 cites the paragraph "Planes of a quotient"; the elliptical sentences in the proofs of Proposition R3 (classes (iii), (iv)), Theorem W2, Proposition R3' and Lemma `lem:E:pattern` (c) are complete sentences now. |
| MINOR 11 | "applied to the preimages A_i of the two planes and to the classes, read as functions on A_i". |
| MINOR 12 | `\dirs(A)` defined for affine subspaces in the paragraph "Setting". |
| MINOR 13 | The proofs of Theorems W and W2 name the computations they rest on. |
| MINOR 14 | First paragraph of Section E.8 without agents; places in the provenance paragraph at the end of the section. |
| MINOR 15 | Pointer to the notes removed; the last paragraph of Section E.9 says what the own program checked. |
| MINOR 16 | `\reform{14}` at both propositions. |
| MINOR 17 | For the editor (see (b), point 9). |
| unmarked additions | Marked: R17, R20, R19. |

No finding of the review was rejected.

After that repair the author of the paper changed two places of Appendix E: the provenance paragraph of the lemma that passes to all completions now cites the counterexample of Remark A.6; and the limit marked [GAP 3] now cites version 2 of `verification2/theorem-P-C1-check.md`, Section 3.

### Appendix H (`aH-level6.tex`, sha256 6f933db8f6009577ae10c418797f3ba1fbcf457c477f797b3c4478b62b126a11)

Review: 2 errors, 2 gaps, 10 unclear, 22 minor; by the reader no wrong proof step and no wrong number. All findings were followed except three notes without a request.

- Error 1: the definition of (CERT$'_f$) had lost the clause "each with $K_5>f$"; restored in the definition and in Section 4; the proof of Lemma F says that the smaller set meets the definition; two new paragraphs "What the corollary rests on" name the clause for runs J and K.
- Error 2: the sentence that introduces the tree statements (T19), (T178), (T80), (T14) was too wide for nodes with free labels; corrected; (T80) is stated for 74 nodes without the clause and 6 nodes with it; fact (F4) is stated for nodes without free labels, with a sentence on what is not said; new remark "How a tree statement is to be read".
- Gap 1 (proof of Lemma N, step (2)): the argument that every top has the numbering form is written out, and the count of 8 tops follows from it; one sentence on classes added in step (1); the combination of the two steps written out.
- Gap 2: the statements recalled from Appendix E are cited as statements (the corollary on the nodes, Proposition R3 (b), (c)), not as proofs; Lemma N$_B$ and Proposition TT follow the revised Appendix E (configurations of 128 nodes; Propositions R3$'$, R4$'$ for every configuration).
- Statement (K$_b$) of Corollary (MAX$_6$) is restored to the form of the source (without "or is top-blind"); one clause says that it implies the form that Proposition S8E-b needs.
- Evidence and provenance paragraphs: the reports in their own words; the report on Corollary S9 read version 1 of the note; (J1) to (J5) are not verified by that report (Claim C8); three decimals after "<" rounded up; the introduction names the claims behind the hypotheses.
- Reformulation marks H.5 to H.12 added (list in `paper/reformulations.md`). The new remark shifts the numbers of the statements of Appendix H by one from H.4 on.
- Checked after the repair by the reader's three programs (numbers, nodes, text: all OK) and by `checks/paper_numbers.py`.

### Appendix I (`aI-level7.tex`, sha256 5befb72eb6eee3b2360274b6020d34d5ec4ad486de177b009c9f8b2745bf48eb)

Numbers of statements are the new ones; "old" refers to the reviewed version.

| finding | change |
|---|---|
| **ERROR 1** (old Lemma I.14 and Definition I.11 more general than the source) | Lemma I.15 is stated for a frame in $\mathbb F_2^7$ and an element $\Phi$ of $G_7$; its title, statement and proof name $G_7$ and $H_7$ only. Definition I.11 no longer has a "level $d$": a frame is a frame in $V$, where $V$ is $\mathbb F_2^7$, $\mathbb F_2^6$ or a quotient $\mathbb F_2^7/\langle g\rangle$ (the three cases that are used), and the definition says what the labels of $V$ and a completion are in the third case. The provenance paragraph quotes the source's sentence and names `lem:E:pattern` for $G_6$. Notes: R9. |
| **GAP 1** ((R3$'$), (R4$'$) not derived) | New Lemma I.13 (`lem:I:nuE`, [R I.14]): for frames in $\mathbb F_2^6$ the inflations are the nodes $\nu_B$ of `def:E:nuB` and $\nu_T$ of `def:E:nuT`, with a proof that compares the definitions (it replaces the unproven sentence "They are the inflations"). New paragraph after Computation I.16: the classes of the patterns are the classes of `comp:E:classes` (reference frame, `lem:E:pattern` (b)). New Lemma I.18 (`lem:I:R34`, [R I.15]) with the parts (R3$'$), (R4$'$) for frames in $\mathbb F_2^6$ and (Tr) for the transport from $\mathbb F_2^7/\langle g\rangle$; proof through Lemma I.13, `prop:R3` (c), `lem:E:transport`, `prop:R3p`, `prop:R4p`. New paragraph "For which completions (R3$'$) and (R4$'$) hold, and why": all completions, pair-free or not; single certificates bound all completions (`thm:five`), trees bound pair-free completions (`prop:tree` (b)), `lem:E:pf` extends the bound and needs "no half-placed direction" and "no block with both labels of a direction", both stated in Appendix E for these nodes. The proof of Proposition AV now says that the restriction is read through a transport and cites (Tr). Each sentence was checked against `aE-twotop.tex` (sha256 above); checks 5 and 6 of list (e) test the identifications. |
| **GAP 2** (Lemma I.19 applied to restrictions) | Proof of Proposition AV (a) and (b): after the restriction is shown to be 2-blind with a top for a plane of $\mathbb F_2^7/\langle w_i\rangle$, the sentence "By Lemma `lem:I` (b) a transport makes of it a partition of level 6 that is 2-blind with a top, with the same $H_6$" is added; row "Lemma `lem:I` (b)" in the table of inputs. `lem:I` (b) in `aH-level6.tex` says exactly this (2-blind with a top corresponds to $\mathcal T_6$; $H_6$ corresponds). |
| **GAP 3** (the claims of the main text) | Not in this file (the editor changes the main text). In the appendix: the table of inputs names Computation I.6 and Computation I.16 (= `comp:E:classes`) as inputs, says that `lem:R2` rests on `comp:E:R2` and that `prop:R3p`, `prop:R4p` rest on computations of Appendix E; a sentence after the table lists all computations among the inputs of the theorem. |
| instruction 5, MINOR 1 (inputs on which Verifier 2 relied) | The provenance paragraph of Lemma I.18 and the last provenance paragraph name Theorem 5 of `d6-light.md` (`verification2/shallow-search-check.md`) and the checker `treechk5` with its controls (`verification2/theorem-D-check.md`); both files are in the table of files with bytes and sha256. The opening paragraph refers to the full list. |
| instruction 5, MINOR 3 (versions that the earlier reports read) | Said in the provenance paragraphs of Section I.4 (classes; `structure-theorem-check.md` on version 2 of the addenda and an older archive), Section I.5 (`shallow-addenda-check.md` on version 1) and Section I.6, each with a reference to [GAP 1], [GAP 2] of Appendix E. Notes: (b) 4. |
| instruction 6, UNCLEAR 1, MINOR 11 (half-placed directions) | The hypothesis "no direction is half placed (for every direction, both labels are placed or both are unplaced; Definition `def:node`)" is in the statement of Theorem R$_7$; the proof says where it is used (decomposition, fact (iii)). The convention of Section I.1 is shortened to the words of `def:node`. It is said that the property holds for the nodes $\mu^7$ (paragraph "The nodes $\mu^7$" and proof of Corollary R1$_7$), for the inflations (paragraph after Definition I.11, and in the two paragraphs on the nodes of level 7), for the level-6 node $\mu$ in the proof of Lemma I.19, and for $\nu_B$, $\nu_T$ in the paragraph on (R3$'$), (R4$'$). Words: "unplaced", "free direction", "half placed"; "free label" does not occur; "the value at $y$ is free" in the proof of Lemma C became "can be chosen". |
| instruction 7, UNCLEAR 2 (the inputs $\max H_5$, $\max H_4$) | The two paragraphs and the two rows of the table now say that `comp:H5` and `comp:H4` are stated for every partition, pair-free or not, and where the bound is applied to a partition that need not be pair-free: the partition $P'$ with the united block $Y$ in Theorem R$_7$ (also for pair-free $P$), the corresponding partition of the 30 sub-labels in Theorem R, and the level-5 restrictions in the crude bound (pair-free if $P$ is; the generality is needed there only because the theorem is for all $P$). The sentences with `lem:pairfree` (b) are removed. |
| UNCLEAR 3 (clashes of letters) | New paragraph "Local notation" in Section I.1 ($B$, $M_z$, $G$ and $G_3$, $G_7$, $D_0,D_1$, $\kappa$, $c$ and $c_6$, "keep pattern" against "pattern", frames). Renamed: "keep pattern" for $z$ throughout; frame $c\to\mathfrak c$; the classes $D_1,\dots,D_4$ are "the four classes with $a\cdot s=1$" (so $D_0,D_1$ are direction spaces only); pattern labels $(\tau,\beta)\to(\tau,\delta)$; functional of Lemma C $\varphi\to\psi$ and in case (I.1) $\varphi\to\eta$; map of labels $\phi\to g_\varphi$ (Lemma I.7) and $\phi\to\Phi$ (Lemma I.15); sub-label $\ell\to l$. **Not renamed** (letters of the source and of Appendix E, explained in "Local notation"): $B$, $M_z$, $G=T_{w_0}\cap T_{w_1}$, $\kappa$, $c$. |
| UNCLEAR 4 ("a node $\nu^7_B(t_0,t_1,\chi)$" hides the configuration) | "Configuration of type B of level 7" (with frame and index $\sigma$) and "twisted configuration of level 7" are defined; Lemma I.14 (b), (c), Corollary I.17, Lemma I.20 and Proposition I.21 name the configuration; the $s$ and $w_1$ in the proof of Proposition AV are those of the configuration. |
| UNCLEAR 5 (rule (g3)) | The reason is written out: $\kappa_\gamma,\kappa'_\gamma$ share labels with $\lambda_\gamma$, so they lie in one block and form a pair of the top of their side; "the other side" in place of "that side". The gluing paragraph now starts from (i), (ii) of the present Definition `def:top`. |
| UNCLEAR 6 ("three pairs of different types") | Replaced, in the conventions and in the setting, by "three pairs such that the two classes of each pair have different types". |
| MINOR 2 ("the same rows") | "The table above contains the inputs of the table of the source, arranged by the labels of this paper, and in addition the statements of Appendices E and H through which the forms used here are obtained." |
| MINOR 4 (assumption (b) of the classes) | The text after Computation I.16 says that the programs built the 384 nodes of level 6 and applied the maps of level 6, and that the statement on patterns follows by the argument given; the designs agent's computation is named (through Appendix E) in the provenance paragraph. |
| MINOR 5 (duplicates of Appendix E) | Computation I.16 is declared to be `comp:E:classes` (title, text, table of inputs). Lemma I.19 stays (proof from the prescribed labels `thm:R`, `lem:R2`), with `cor:E:R1` named in the provenance paragraph. Lemma I.15 names `lem:E:pattern` for level 6. The transport map of Lemma I.7 and the rules (t), (g) stay written out at level 7, because Appendix E states them at level 6 only. |
| MINOR 6 (`lem:O` at the bijection of the quotient) | "Two such bijections differ by a linear bijection of $\mathbb F_2^5$, which acts on the labels of level 5 as an element of $G_5$; so $H_5(P')$ does not depend on the bijection (Lemma `lem:O` (c))." |
| MINOR 7 (language) | "iff" replaced by "if and only if" everywhere (in case (III.2) by three sentences); the incomplete sentences are completed (proof of the crude bound; "The evidence does not cover the following: …"; "The proof does not use the following: …"); "the author" replaced by "the reductions agent". |
| MINOR 8 (internal documents outside provenance) | "The source proves it directly" removed; "The letters are those of the internal documents"; the file names of the paragraphs on Computations I.10 and I.16 moved into provenance paragraphs (a new one after Computation I.10); Remark I.20 removed, its content is the last paragraph of the last provenance paragraph ([R I.1]); the sentence on the source's form of Lemma INF moved into the provenance paragraph of Section I.5. The paragraphs (c) on the evidence still name the roles "the reductions agent" and "Verifier 2", as the conventions ask. |
| MINOR 9 (reduction to $w_0=e_7$, $w_1=e_6$) | Sentence added in (a) of Computation I.10: a linear bijection of the points induces an element of $G_7$ that carries the setting to the setting, as $g_\varphi$ in the proof of Lemma I.7. |
| MINOR 10 ($\varphi$ and $\phi$) | $g_\varphi$ in Lemma I.7; $\Phi$ in Lemma I.15 and Corollary I.17. |
| reviewer's table, I.6 ("says less": $P_{111}=0$) | Said in the provenance paragraph of Section I.2. |

**Findings not followed, or followed in another way.**
- UNCLEAR 3: the letters $B$, $M_z$, $G$, $\kappa$, $c$ are kept (they are the letters of the source, of the reports and of Appendix E; renaming them would make the comparison with Appendix E harder) and are explained in "Local notation".
- MINOR 5: Lemma I.19 is not replaced by a citation of `cor:E:R1`, because that label is not a prescribed one; the proof from `thm:R` and `lem:R2` is three lines. The editor can replace it.
- GAP 1: the reviewer proposed a paragraph of text; I made it two lemmas with proofs (I.13 and I.18), so that the forms (R3$'$), (R4$'$) are numbered statements with a `\reform` mark.
- The former Remark I.20 was removed instead of reworded (first option of MINOR 8). The statement count went from 20 to 21 (two lemmas added, one remark removed).

After that repair the author of the paper changed one sentence of Appendix I (the evidence for the two properties of the nodes now cites `verification2/S0-hypothesis-check.md`).

## 4. Parts that are in the PDF and not yet released

Sections 7 to 12 and Appendices B, C, F1, F2, G, J are included in their present state and will change; their changes will be listed when they are released. Since the working draft: Appendices B, C, F1, F2, G were revised after their first reading (reviews in `paper/reviews.zip`); Appendix J is new; Section 7 has a table of all computations with their claims, a wider Claim C9, and new wording in Claims C5 to C8 and C10 to C13; Section 9 has the items on the tree checkers and on the hypothesis of the pair-free reduction with its table; Section 10 is rewritten. The wording on the defect of the tree checkers is not final.

## 5. Files of stage 2

See the message of the reductions agent to the orchestrator and `STATUS.md`; the sha256 of every file is given there. Companion files: `paper/reformulations.md`, `paper/source-errata.md`, `paper/s0-table.md`, `paper/reviews.zip`, `paper/checks/*.zip`.


## 6. Stage 3: Appendices F1, F2 and G released

**No part that was released in stage 1 or stage 2 has changed since stage 2**: the files of Sections 1 to 6, of Appendices A, D, E, H, I and the preamble are byte-identical with those of stage 2 (compared with the source archive of stage 2). Of the parts that are not released, Section 9 and nothing else has changed since stage 2 (below).

Each of the three appendices was read against its internal sources by a reader (a sub-agent of the author of the paper; reviews in `paper/reviews.zip`) and repaired by its writer. In Appendix G the statements and proofs are released; its last section (assumption on the checker programs, items (L1) to (L6), the table of the programs) describes a state of knowledge that was still changing when the stage was closed.

### Appendix F1 (`aF1-pairs-QD.tex`, sha256 f7aef7c432e59f1b40e2610bf47992c0544ef40d25d73d80f3bab1269d61cd16)

Line numbers are those of the second version of `aF1-pairs-QD.tex` (663 lines).

Decisions. G1: the form of the verifying report is taken ("in each mode no two consistent cases have the same node"), after looking up the sentence in `verification2/theorem-D-check.md`, Section 3, and after checking it on the lists (list (e), items 2 and 12). The join of the classes is not changed. G2, G3, G4: the proposed sentences were checked and are right; they are used with small changes of wording. No finding of the review was refused.

| finding | line | change |
|---|---|---|
| M1 | 5 | "For the pair-free completions in which no free label lies in its home block" added to the sentence on rule (L) |
| editor 1 | 7 | "for this appendix" and "the reader" defined once |
| M7 | 19, 66, 101, 131, 136, 140, 365, 377 | the spaces other than $\mathbb F_2^5$ are the spaces $E_g$ only |
| M4 | 60, 334, 338, 531, 539 | the map of Step B is $h_B$; line 60 uses $\psi$ |
| editor 1 | 123 | evidence of `comp:F1:zero`: the reader; the sentence on code reading corrected |
| U4 | 163 | meaning of the conditions where $\sigma(i)$ is not defined (R17) |
| U2 | 200 | new paragraph "The 22 class maps of the standard pattern" (R18) |
| U2 | 214 | evidence (b) of `comp:F1:PP` refers to that paragraph |
| E1 | 216 | "with the same numbers by type (384, 192, 952; none of mixed type)"; the numbers for each $g$ and "pairwise different" are counts in `pairs6_out.txt`, in no source document and in no report, counted again by the writer and the reader; limit sentence in the words of the report |
| U2 | 229, 231 | `comp:F1:UV`: reference to the 22 class maps; the reader |
| U6 | 353 | Remark (3): the clause on the exchange of the hyperplanes is attributed to the addenda |
| M2 | 375, 543 | "2-blind for $\rho$ with the top $t$", "2-blind for another plane with a top" |
| M6 | 397 | evidence of `comp:F1:tops` in three parts; the quotation is of the report, the log line is named as a log line |
| M3 | 427 | "free labels of the case and of its node", with the reference to `def:free` |
| G1 | 452 | `comp:F1:Denum` (v): "no two consistent cases have the same node" (R11) |
| G1 | 460, 462 | evidence: the programs of the structure agent have the weaker form; the report of Verifier 2 is quoted; where the number 16,896 comes from; the reader; "no program was read as code by a second agent" replaced by the sentence of the report |
| U2, U3 | 465 | class maps: reference to the 22 maps; $c$ is the lowest binary digit of $w+32$ (R19) |
| G2, G3, M8 | 471 to 483 | proof of Lemma `lem:F1:Dmaps` rewritten: uses `comp:F1:zero` and `comp:F1:tops`; the six maps of the plane; the pattern symmetries in three steps; conditions (1), (2), (H) of the image case one by one; Lemma `lem:F1:Dinv` (b) and (c) (R12) |
| U1 (a) | 489 | `comp:F1:Dclass` (i): the representative of a class |
| U1 (a), (b) | 490 | (ii): the map $\chi$ of `swapD.py`; "these numbers refer to the representatives and to the maps just described" (R15) |
| U1, M5 | 491 | (iii): "of the class with the smaller number"; "no other direction is half placed"; "no block of one of the 178 nodes contains both labels of a direction" |
| U5 | 514, 516 | evidence: output file of the exchange; (ii) has one producer, Verifier 2 verified the consequence; "23 maps" in the words of the report; `S0-hypothesis-check.md`; the reader; the check of the published files |
| G1 | 535 | Step 3: the two cases have the same node, so by (v) they are the same case |
| G1, U1 (c), (d) | 537 | Step 4: existence of $\chi$; the case $\mathsf r^*$ with $\mu$ and $\sigma^*$; conditions (1), (H) checked (R13) |
| editor 6 | 545 | Remark (2): "half placed direction", "fully placed or free" |
| G1 | 551 | provenance of Theorem D: Step 3 uses (v) as Verifier 2's re-derivation of Step 6 does |
| M9, M3 | 557, 559, 562 | "such a label" in the place of "free label"; the redundant condition is explained |
| G4 | 567 | proof of rule (L) for two labels: two sentences added (R14) |
| editor 5, M5 | 577 | `comp:F1:children`: no half placed direction and no block with both labels of a direction in the children and in the 19 nodes; 65 and 113 |
| editor 5 | 580 | new paragraph "Half placed directions" (R16) |
| editor 5, 6 | 585, 587 | evidence: "half placed"; `S0-hypothesis-check.md`, Section 5; the split 33 + 21 + 11; the reader; own counts |
| editor 5 | 595 | provenance of the new paragraph |
| files | 615, 642 to 646, 661 | `S0-hypothesis-check.md`; the class files, `logs_swap_DD.txt`, `swapD.py`; the programs of the reader |
| M10 | notes | `def:free`, `lem:pairfree`, `rem:A:gap1` added to the labels of other parts |

Evidence sentences (decision 1 of the editor). Every sentence of an evidence or provenance paragraph that says what a report contains was compared with the report. Changed besides E1: line 123 (code reading), line 216 (limit: "Verifier 2 did not check ... as code", the words of `addenda-v6-check.md`, Section 6), line 397 (report quoted; log line named as such), line 460 ((v) of the structure agent's programs is the weaker form), line 462 ("it confirms (iv)"; (v) quoted; limit in the words of the report's Section 10), line 516 ("23 maps" quoted; (ii) not computed by Verifier 2). All other sentences agree with the reports.

### Appendix F2 (`aF2-pairs-EF.tex`, sha256 7f9140dba6b98f255f98e552432314c6e10b2d9a863ac6037e75559886ec7ad4)

Review: 1 error, 4 gaps. The writer's own record of the revision is the list of reformulations of the appendix, entries F2.11 to F2.21 (`paper/reformulations.md`), and the items marked "revision" in list (e) of `aF2-notes.md`. In short:

- Error 1 (the remark on the exchanged form of kind E, third paragraph): the sentence on "6 and 5 of the 11 recorded partitions" was wrong as worded; it is reworded and names the file it is computed from.
- Gap 1 (kind E on a hyperplane of level 6): new Lemma `lem:F2:Epat` (the definition through a transport and the definition through pattern sets agree; the patterns do not depend on the identification); the remark `rem:F2:Eimg` of the first version is removed, its content is in the lemma and in the proof of Lemma `lem:F2:img`, which now goes through transports to level 5.
- Gap 2 (Step 5 of the proofs of Theorems E and F): new Lemma `lem:F2:second`; the removed label of the pattern is an unplaced label of the node of every listed case, by the last sentence of the two computations of the lists.
- Gap 3 (Corollary `cor:F2:Fcor`): the hypothesis is stated for the 96 nodes, and the proof goes through the last paragraph of Theorem F (the first version said "as for" the corollary of Theorem E, which did not cover the case with the two kinds F in the other order).
- Gap 4 (Theorem F, Step 7): the exchange map of a case is defined by three properties of the node of the case, and the two facts that make its image the node of a case are written out.
- Words: the label of a pattern of kind D that is taken out of its pattern set is called its "removed label"; "free label" is used for nodes only (Definition 2.11).
- Counted for the revision (program `chk4.py` of the writer): in each of the 18 class nodes with a free label (6 ED, 6 F_1D, 6 F_2D) the direction of the free label is the only half placed direction; no other class node of Theorems E and F has one; no class node has both labels of a direction in one block.

### Appendix G (`aG-trees.tex`, sha256 fa1214c87f1458b8e031a83f0dfaca3d203a306595d39607f496138358a814f1)

Review: 1 error, 4 gaps, 7 unclear, 11 minor; no mathematical error. The writer's table of what was changed (line numbers of the version of the writer, before the later changes of the author of the paper):

| finding / decision | what was done | lines |
|---|---|---|
| ERROR 1 | controls of rule (S) are attributed to `treechk4` (checked by me in `controls4.py`); "not covered" says that the code of rule (S) is supported by these controls only, what the reports give for `treechk6` (one accepted test with a SYM record; comparison with `treechk5` on 96 certificates without RULEP), and that rule (S) occurs in no tree of the paper, with three reasons (my count on the 2 x 1,306 records; `paper-trees.md` 1.3; `theorem-D-check.md` 7b) | 525, 538 |
| GAP 1, decision 2 | Assumption restricted to the runs of the claims; new paragraph "The limits of the programs, and one defect" with (L1) to (L5) (the state of that revision; the paragraph now has the heading "The limits of the programs, and a defect of all but five of them" and the items (L1) to (L6)); the sentence "A limit can only lead to a rejection" deleted; the defect added to "not covered" | 502 to 505, 507 to 514, 534 |
| GAP 2 | "By the designs agent's comparison, root by root, ..."; Verifier 2 read the records of its own checker only | 523 |
| GAP 3, decision 3 | version read stated at each citation; "statement of the author" where nothing shows that the sections are unchanged; the four reports (and a fifth) named; statements on `treecheck2p` labelled as its author's | 141, 163, 200, 379, 464, 468, 533, 540, 545 to 549 |
| GAP 4 | Remark G.26 reworded: the property of the children comes from Definition `def:free`, Computation `comp:F1:children`, Corollary `cor:F2:roots`, not from Lemma `lem:ruleL` | 460 |
| decision 4 | sentence in Proposition G.21; Remark G.22 (pair-free only; Lemma `lem:pairfree` (d); two hypotheses; false without the first; only in Appendix E); Remark G.23 (table of the rules at a node with a half placed direction; the reviewer's computation kept apart) | 16, 407, 423 to 446, 466 |
| decision 5 | (F) is the rule of an inner node in every list of rules (Remark G.8, Definition G.19, "What a checker does"); the counts 217,660 / 11,440,644 = 11,439,961 (D) + 681 (P, verdict B) + 2 exempt and both byte totals, each with what it counts | 159, 385, 490 to 494, 523 |
| decision 6 | Proposition G.24: "not used" in the heading and in the first sentence | 448, 449 |
| UNCLEAR 1 | Remark G.4 (4) replaced by the proposed two sentences | 124 |
| UNCLEAR 2 | Lemma G.7 kept without (N1), marked `\reform{7}`, source of the generality named in the provenance; two immediate statements added (no child for a completion with the pair in one block; the half placed directions of the children) | 147, 150, 154, 163 |
| UNCLEAR 3 | "equal to the stated values" taken out of check 6; sentence on the checkers after the definition; provenance says where check 1 and the comparison come from; the three behaviours in Section G.8 and in "not covered" | 135, 138, 141, 498, 539 |
| UNCLEAR 4 | record $(p,u,v;h;n_L,n_F)$; $F_\nu$, $L_\nu$ defined from the names; one notion ("passes") in Definition G.20; $\theta=t_p/t_q$ everywhere; record $(p,u,v;D)$ with $|D|$ | 128, 135, 196, 345 to 356, 397, 488 |
| UNCLEAR 5 | the quotation removed; the sentence now gives the author's statement of `paper-trees.md` 7.2 (rule (R) of `treecheck2` written from Theorem R before the record existed; it does the six checks of the record) | 520 |
| UNCLEAR 6 | "the same totals of inner nodes and leaves"; the sentence on the trees at 4725 and earlier thresholds replaced by a pointer to Section 7 and Appendix J | 523 |
| UNCLEAR 7 | Computation G.15 kept (its label is used in Section 7), with a derivation from Theorem P and `comp:H4` after it, marked `\reform{8}` | 311 to 316, 318 |
| MINOR 1 | sentence on letters with two uses at the start of Section G.1 | 24 |
| MINOR 2 | "two different classes" | 205 |
| MINOR 3, decision 8 | "half placed" everywhere (no hyphen); "unplaced"; "free direction" as in Definition `def:node`; "free label" only as in Definition `def:free` | 24, 58, 147, 175, 193, 322, 325, 345, 387 and others |
| MINOR 4 | no change needed: `app:J` exists now | |
| MINOR 5 | (F3) is verified in `corollary-S9-check.md` (version 1, which read version 1 of `corollary-S9.md`) | 379 |
| MINOR 6 | Sections 3.2 and 4 of `shallow-search-check.md` cited | 48 |
| MINOR 7 | "runner" paraphrased; no internal document is named in the running text of Section G.8 (the quotations of the first version are paraphrased) | 518 to 521, 536 |
| MINOR 8 | the second producer on a sample of 25 roots | 537 |
| MINOR 9 | third way against circles; what the printed $n_E$ counts | 496 |
| new source | `designs/paper-trees.md` read in full; used in Sections G.2, G.7, G.8; eight rows added to Table 2 | 141, 464, 466, 468, 545 to 549, 582 to 589 |

Also changed without a finding: the generator "finds weights by a heuristic" (first version: "in floating point"; `paper-trees.md` Section 2 says that the designs agent's generator uses integer arithmetic in certificate mode) (line 500); a node that is a partition is a leaf of rule (D) with `W 1` (lines 138, 486); "not covered" has new items on the agreement being on accepted streams only, on the output of the first checker that was not collected, and on `treecheck2p` and half placed directions (lines 533, 536, 540).

After that repair the author of the paper changed the last section of Appendix G several times, as the facts on the defect of the checkers came in (18 November 2026, 21:25 to 22:35 UTC): the assumption on the checker programs now says that in the generality "for every stream" it is false for every checker of the project other than `treechk2` to `treechk6`; item (L1) names the Python checker `pb_check.py` as well; (L2) to (L6) are rewritten from `verification2/checker-W-range.md` (Proposition W; the tie of the two checkers of the 1,306 trees; the three tolerated forms) and from `structure/tree-checkers-reading.md` (second reading of Proposition W; Lemmas 1 to 3 on the exact ranges; the scan of 1,186 streams); the statements of the designs agent on its earlier checkers are in (L5), marked as not yet in a report; a table of all programs that read certificate numbers is new (Table "The programs that read certificate numbers"), with open cells marked; Remark `rem:G:pf` (2) cites the counterexample of Remark A.6.

### Section 9 (not released), changes since stage 2

The table of Section 9.6 has a third column (the report of a second agent that exists by now or is ordered, for each place), a new row (Definition `def:F2:pattern`, Lemma `lem:F2:img`) and one more remark in the row of Appendix H; item 7 of Section 9.2 refers to the new table of Appendix G.
