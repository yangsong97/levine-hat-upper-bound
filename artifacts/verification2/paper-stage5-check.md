# Paper, stage 5: short check (own diff against stage 4; my findings 2 to 6; [GAP 2] and the paragraphs on the two readings of $\max H_4$)

Verifier 2. Written 04:06 UTC, 19 November 2026 (clock of my machine, read before this line was written).
**No sub-agent task was used for any part of this report.** Everything in it was read, compared, programmed and run by me in this session.

**What this is.** The short check that the orchestrator ordered for stage 5 of `paper/`: (1) is it so, by my own diff of the sources, that no
statement and no proof changed against stage 4; (2) are findings 2 to 6 of my stage-4 report answered rightly; (3) do the reworded [GAP 2] of
Appendix B and the paragraphs on the two readings of the proof of $\max H_4$ say what my report and the structure agent's report say, and no more.

**Files** (sha256 by my own `sha256sum`, equal to the orchestrator's): `hat-game-bound.pdf`
662dda9d7d9f40695d884424c2563fd1ecbb3f3d91b202fdd95b6dfcd9c31a2a (432 pages); `paper-src.zip`
51df6d9ca20b429032c843d7a81e5509216dd353beae016d1274b086ad74b59b (284 members, 275 files); `changes.md`
f7efe5cea4c8dead69ad1c05c57544044d6bf5bb49fcb51db078120cc5f84c2c; `changes-stage5-wording.md`
02319a055c059adc24c37dc40adf6e54eb35897045b2db7b0141fa4176860269; `source-errata.md`
46c0a2c19b8b5573c17dd60693aea1ce748954efd0c9a665a2c4ff714607d47d; `report-b.md`
9ea10989fa03074219d352951e75ed242fd4ccf0d1d76025a5386d9176386c8a. Base of the diff: `paper-src.zip` of stage 4,
721303b436cf9ec055ea1f682f86a0afdc7997f064844d77f48b4f788c81a1ed (245 members, 236 files), which I had checked. I read the source files of the
archive; line numbers are theirs.

**Labels.** *proven* = I derived it again. *computed* = a comparison of bytes, strings, counts or hashes, or an exact computation, with a
program of mine on my machine. *compared* = a sentence of the paper was held by me against the report or the log that it speaks of. Nothing
was decided by floating point.

## 0. Verdict

| question | verdict |
|---|---|
| (1) No numbered statement and no proof changed since stage 4 | **TRUE** [computed, own diff]. All 445 environments of the kinds theorem, lemma, proposition, corollary, definition, remark, example, computation, claim, assumption and proof are the same strings, in the same order, in both stages; no changed group of lines touches one. New mathematical text outside these environments: one paragraph, (W1) to (W6) of Appendix B, **right** [proven], and one sentence on the program in Step 1 of the algorithm of Appendix C, **not compared with the program** |
| (2) My findings 2 to 6 of stage 4 | **all five answered rightly** [compared; the tables computed again] |
| (3) [GAP 2] and the paragraphs on the two readings | **they say what the two reports say, and no more**, with **one exception of wording** (finding S5-1: in Section 9.1 two sentences on my report stand where they read as sentences on the structure agent's). The sentence of [GAP 2] on my program rests in the paper on a comparison by the solvers agent; **I made the comparison myself: it is true** [computed] |

**No error and no gap in a statement or a proof: none of them changed.** One finding of wording (S5-1, reported at 03:49:23 UTC), three
remarks, and one correction of a count in my own stage-4 report (Section 6).

## 1. The diff [computed]

`diff_files.py`: stage 4 has 236 files, stage 5 has 275; none is only in stage 4; 39 are only in stage 5 (`changes-stage5-wording.md`,
files of `checks/`, `diffs/*.stage4.diff`, `patches/`); 30 are changed; 206 are equal byte for byte.

`diff45.py`, over the 46 `.tex` files (the templates `checks/aJ-tpl-*.tex` of Appendix J included): 26 are identical (Appendices A, D, F1,
H, I, the preamble, Sections 1 to 6 and 12, the `standalone-*` files, one template). In the 20 changed files I cut out every environment of
the eleven kinds named above, with its text: 445 in stage 4, 445 in stage 5; as strings 0 are only in stage 4 and 0 only in stage 5; in every
file they come in the same order with the same text; and of the changed groups of lines (aB 20, aC 12, aE 4, aF2 1, aG 6, s7 4, s8 5, s9 45,
s10 1, s11 1, main 1, the files of Appendix J) **none touches a line of such an environment**. The 13 claims of Section 7 are environments
of this count; the text on evidence after each claim is not, and it changed (4 groups).

So the sentence of page 1, "Since stage 4 no numbered statement and no proof has been changed", is true. The environment `provenance`
(103) is not a statement or a proof and is not in this count; provenance paragraphs changed, as the paper says.

For every changed line I made a word diff (`diff45_<file>.txt`) and read those of aB, aC, aE, aF2, aG, s7, s8, s9, s11, main and the parts of
the Appendix J templates that speak of my reports or of the structure agent's reading.

## 2. New text outside the environments that is mathematics

**Appendix B, paragraph "Steps that the text above leaves to the reader", (W1) to (W6)** (`aB-inputs.tex`, lines 163 to 172; PDF pages 100
and 101). It follows the proof of Proposition B.A4, which is unchanged. I derived each step [proven]:

- (W1) the basis of Lemma B.sorted exists: two elements with the highest bit $p$ differ by an element of $W_p$, so $W_{p+1}/W_p$ has
  dimension 1 or 0 and exactly $r$ positions occur; the reduction clears the earlier positions and does not touch the later ones. Right.
  (The wording is fuller than the two lines of the structure agent's remark W1; the argument is the same: the positions through the
  subspaces of the elements below a position, then the reduction by the earlier basis vectors.)
- (W2) the symbol $u|_V$; (W3) $T\mapsto L(T)$ is a bijection of the hyperplanes and $(gP)|_{L(T)}$ is the image of $P|_T$; (W5) rule (i) on
  the path: the node and $P'$ induce the same partition of the placed labels of $T_n$. Right.
- (W4) a search without a leaf: the proof gives $h(P)\le4860-L$ for every $P$. Right. The number of the run at $L=72$, 16,671,664 leaves, is
  that of my own log [computed in stage 4a].
- (W6) the three smallest directions: two different subspaces of dimension 3 of $\mathbb F_2^4$ meet in dimension 2; the three common
  directions lie in $T_8$ and are below 8, the other four are 8 or more. Right.

The paragraph says that my report "does the third, the fifth and the sixth of these steps in its own derivation". True: Section 2.3,
Section 4 item 3 and Section 4 point (a) of `paper-stage4a-check.md` [compared].

**Appendix C, Step 1 of the algorithm** (`aC-search.tex`, line 370): the sentence that the program also computes the bound with a second
routine without the terms of the table $\varphi$ and stops if that number is larger, with the remark that this is a one-sided test. It is in
no environment and, as the paper says, no proof uses it. **I did not compare it with the program.** The paper gives it as the sentence of
the author of the program.

## 3. My findings 2 to 6 of stage 4

- **Finding 2** (Section 9.7, item 10; `s9-status.tex`, line 364). Now: "for every stream in which no number of a weight line has more than
  18 digits, no overflow of an integer can change a result (one value can overflow in the reading of a weight line with a number of 19
  digits, and it is discarded …)". This is Proposition W with its hypothesis. **Answered rightly** [compared]. A search of all `.tex` files
  for the old wording finds it nowhere.
- **Finding 3** (table and diagram of Section 8). The row of Proposition TT now has Claims 9 and 10. Lemma O is in the rows of Propositions
  S9a-F, S9a and of Lemma H.4725; Lemma I and Proposition C.LM are in the row of Proposition TB1 (its proof uses both). The diagram has
  Claim 1 and Claim 3 in the first two columns. **Answered rightly** [compared, and `s5_chain_check.py`]. I read the proof of Proposition TT
  again for this: it takes from Theorem W the distinction of the positions (the recalled statements), not its bound, so Claim 1 does not
  belong in that cell.
- **Finding 4** (rows behind the folder) [computed, programs `s5_filetable_*.py`, `s5_manifest_check.py`]. Appendix B, table of files: 74
  rows; **65 rows of files of the folder, all equal** in size and sha256 (64 by the program; the row of
  `literature/yangsong97-levine-hat-bounds-22a8342.zip` is printed in two parts and was compared by hand: 1,200,932 bytes, 1a8e76f5…2be4);
  **9 rows of members of archives, all equal** to the member inside the archive named. Appendix C, table of sources: 52 rows, 50 equal; the
  other two name versions 2 and 3 of `solvers/integer-ranges.md` as such, and version 4 of the folder (155,928 bytes,
  adcc22722d91695f9c5bfe869a1d01c08c9b675885413fd8d1f2ce44860ea0ce) has its own row. Appendix J: 164 rows of files, 14 rows of groups and
  470 rows of archive members, 648 in all, **all equal**; its table of documents 141 of 141. Manifest: 769 of 769 files equal the folder,
  240,915,574 bytes, the number of Section 10. **Answered rightly**; no row is behind the folder as it was when I compared (03:50 to 03:53 UTC).
- **Finding 5** (three quotations in the table of evidence of Appendix C). Row G9: the quotation is now given in full and named as words of
  my note `overview-g13-precisions.md` (06433748f70ba5f536989269cb0bca456eeccb7cca90f409e8651a6b28ad1b79); it is there word for word, apart
  from the bold marks. The words "the use of G9 outside direct mode" are now named as words of the overview; they are there
  (`reductions/proof-overview.md`, a743ba209fb368b500df74bb3cc641b7b8bafe258632535799a9924dc5beb565, lines 13, 35, 110), and in my note as well. Row G13: named as
  "words of the overview"; right in content, not word for word (remark R1). **Answered rightly** [compared].
- **Finding 6** (sentences that the two checks of stage 4 overtake). I searched the 46 `.tex` files for the wordings that the finding
  quotes (`s5_f6.py`): none is left as a statement of the present. Three strings remain, each in a sentence on the past that says what
  exists now ("What was missing until 19 November 2026: … no second agent had written a report …", Section 9.4; "Not re-derived by Verifier
  2 before 19 November 2026; derived again in its check of the fourth stage", row G12; the name of the class "Ordered, not there" in the
  legend of the table of 9.6, which has no row of that class). Appendix C, line 571 (Lemma C.H6caps) states the check of stage 4. Table of Section 9.6: **104 rows: 98
  "Verified", 3 "Read by its author only", 3 "None", 0 "Ordered, not there"** by my count (`s5_tab96.py`), which is the count of the paper;
  of its 84 quotations 80 are in the reports named and 4 are titles of paragraphs of the paper (`s5_tab96_quotes.py`); the table of the 37
  Computations is complete both ways (`s5_tabcomp.py`). **Answered rightly** [computed, compared].
- **Finding 1** (Section 11) was not part of the order. For the record: one sentence now names version 6 of the credit document (65,223
  bytes, b7667836…05c0) and says by its head that versions 5 and 6 add Sections 1.5 and 1.6 and change nothing else; that is what the head
  says. The naming of [Y] is left as it is, by order.

## 4. [GAP 2] and the paragraphs on the two readings of the proof of $\max H_4$

**Places read:** Appendix B, lines 29, 30, 114 to 122, 163 to 207 (program assumption, items "Who checked the written proof of the method",
"The program and its runs", "A second run of the search", "A third run of the search", "The second program", [GAP 2], provenance); Section 7,
Claim 1; Section 9, lines 18, 54, 67, 69, 109, 111 and the rows B1, B2, B2b, B10 of the table of 9.6; Appendix G, lines 22 and 595;
Appendix J, Section J.C1 (`checks/aJ-tpl-1.tex`, lines 7 to 33) and "Who has read this appendix" (`aJ-tpl-0.tex`, line 22); the box of
page 1.

**Mechanical check** [computed, `quotes5.py`]. In the changed lines of 14 files there are 158 new quotations and 138 new numbers of five or
more digits. 74 quotations are, as strings, in my reports or their archives; 27 are in the structure agent's report or its archive
(`structure/paper-appendixB-H4-reading.md` 4882c1fe616389ad35b75b2b2c6088cec0a0ca5c041ed661d8c893e535b3576e, 39,004 bytes; its zip
2af8705ee5fbb577706859bf651418c1b20bfb679e7153265d2848392fd26ccf, 69 files). The 60 in neither I looked at one by one
(`quotes5.log`): titles of items of the paper, words of other agents (solvers, designs, literature), one quotation of the structure agent
that has quotation marks inside, and "without exchange between the two", which is in `STATUS-log-3.md`. The numbers in neither are sizes
of files, which the tables cover, and numbers of other agents.

**Read against my reports and my logs** [compared]. Every sentence on `paper-stage4a-check.md` and `paper-stage4-check.md` is right in
content: the verdicts with their words; what I computed (table of level 3, its orbits, the search to its end at $L=40$, 56, 72, 73; 13, 14,
93, 93 roots; 6,728, 530,680, 16,671,664 and 20,959,072 leaves; the 832 leaves and the 11 orbits with 250,880 partitions); compiler, machine
and times; the 19 degenerate cases (18 refusals and $L=0$); and the limits, as I state them, with my disclosure of what I knew when I wrote
the program. Nothing is claimed for my reports that they do not say.

**Read against the structure agent's report** [compared; the report was read as data, on the orchestrator's order; nothing was exchanged
with that agent]. Its result ("No error and no gap found in lines 30 to 194"), its conditions (Lemma B.avg given Lemma L5), the statement
that for Lemma B.sorted and Lemma L5 it is the author in origin and not an independent second person, its six remarks (W1 to W6), its runs
(97 and 94 seconds, 261,629 leaves), the enumeration over two blocks (536,870,912; 4,256; 26,887,680), the counts of its annealing test,
and "not a blind one" for the comparison of counts: the paper says what the report says. I did not run the structure agent's programs for
this report.

**[GAP 2] and item "The second program"** (lines 198 and 188). What is new rests on version 4 of the solvers agent's report, Section 16,
and the paper says each time that this is a statement and a rerun by the author of the program, not a check by a second agent. The gap is
not said to be closed: four points remain and are listed. **I did not check** the eight states of the source, the transcript, or the reruns
of the states; I read and ran no program of the solvers agent.

One sentence there is about my program, and the paper gives it as "a comparison by the author of this program, on the stored files of
Verifier 2": that my search has the same roots, the same numbers of complete partitions at the floors 4820, 4804, 4788, 4787 and the same
832 leaves. **I made this comparison myself** [computed, `own_v2cmp.py`]:

- member `old/d4_f4787_npf_nok.txt` of `solvers/c1-d4search-rerun.zip`
  (cc5dc9819494f2814074baa4461d8e536f65bbc75e70dcf1f9dc3562cd516198): 37,440 bytes, date in the archive 11 November 2026, 22:52:52, sha256
  ce47d775fd6e5bdf6a3659daa94eac94bb8c14333b0ff630760be99bf475474c; 832 different lines, every one with $\tilde N=11{,}475{,}615{,}744$, 768
  with 5 blocks and 64 with 6;
- as sets of (value, number of blocks, block string) these 832 lines are **equal** to the best leaves of my four runs
  `run_L56_own`, `run_L72_own`, `run_L72_file`, `run_L73_own` of the archive of stage 4a (8c3c0689…1086); my run at $L=40$ has 320 of them;
- the logs of the rerun of states 2 and 3 in `solvers/integer-ranges-files-4.zip`
  (bd67dcf8338bcb9ae776744f000c1331e49aa65a80799482c5535369488a382c) state 13, 14, 93, 93 roots and 6,728, 530,680, 16,671,664, 20,959,072
  leaves scored exactly at the four floors: the numbers of my four logs.

So the sentence is true by my own count. These files of the solvers agent were read as data.

## 5. Finding and remarks

**Finding S5-1 (wording; reported 03:49:23 UTC).** Section 9.1, item "Proofs on paper" (`s9-status.tex`, line 18; PDF page 34). After the
sentences on the structure agent's reading ("… Its six remarks on wording name steps that the text does not say; they are written out in a
new paragraph after the proof, and the text that the two readers read is left as it is.") come: "Its limits, as it states them: no one else
has read its two programs; it did not read or run the programs of the literature agent or of the solvers agent; and for the lemmas of
Appendix A that the proof uses it relied on its check of the first stage. Its four remarks concern the wording of sentences on evidence and
are worked into this version." These two sentences are about **my** report of stage 4a (four remarks; a check of the first stage). Where
they stand, "its" reads as the structure agent, which has six remarks and made no check of the first stage. Remedy: name Verifier 2 in
them, or move them before "The structure agent read the same three sections …". No statement and no proof is touched. The same content is
right in Appendix B, line 183, where each report is named.

**Remarks** (none needs a change before publication):

- R1. Appendix C, row G13: the words in quotation marks, "reaches nodes with 2 or 3 free vectors; the real runs enter direct mode with 8",
  are called "words of the overview". The overview has "… 2 or 3 free vectors, while the real runs enter direct mode with 8" (line 111).
  Same content; not word for word.
- R2. Appendix B, line 188: my 832 best leaves are "line for line" the 832 lines of the file of 11 November. True as sets of value, number
  of blocks and block string (Section 4). The lines of my files have another form (a third number, and the blocks as numbers with spaces),
  so they are not the same lines as text. The solvers agent's report, Section 16.7, has the long form ("as triples (value N4, number of
  blocks, block string of 30 labels)"); the paper has the short one.
- R3. The sentence of Step 1 (Section 2) is not covered by any check of mine.

## 6. Correction of my stage-4 report

`paper-stage4-check.md` (3748d20419b95d7c964f50f2790feff109b41a3b56374f43d9a0ee46e1d23810), Sections 7 and 9,
says of the table of files of Appendix B: "63 rows; 51 equal; 10 are members of archives and were not checked; 2 are stale". **Right is:**
of these 10 rows, 9 are members of archives and 1 is a file of the folder, `literature/yangsong97-levine-hat-bounds-22a8342.zip`, whose
path is printed in two parts, so that my program did not find it. None of the 10 was checked then. All 10 are checked now and equal
(Section 3, finding 4). No verdict of the stage-4 report changes. The published report is frozen and stays as it is; this section is the
correction.

## 7. Not checked

- The new sentences on programs, runs, builds, tests and readings of **other agents** (the 4750 build and its rerun, the states of
  `d4search`, the commands of (T19), the measurements of the designs agent, the audit of the literature agent, and the like), in Appendices
  B, C, G, J and Section 9: not held against those reports, except the quotations found mechanically (Section 4) and the comparison of
  Section 4.
- `source-errata.md`, version 8: I read the diff against version 7 (`errata_diff.log`; entries 46 to 51 rewritten, 54 to 57 new). In
  entries 46 to 48 I can confirm the part on my counts (floors, roots, leaves); nothing else in it is checked.
- `changes.md`, Section 8, and `changes-stage5-wording.md` were not checked as documents; my diff is from the sources.
- The PDF beyond its number of pages, its hash, page 1 and the three places looked up (pages 34, 100, 101). The bibliography.
- Everything that my reports on stages 1 to 4 list as not checked stays so; nothing of it was done here, except the rows of Section 6.

## 8. Programs and logs

`verification2/paper-stage5-check.zip`: `diff_files.py`, `diff45.py` with their logs and the 20 word diffs; `quotes5.py` with
`quotes5.log` and `quotes5_all.txt`; `own_v2cmp.py` with its log; `look_mine.py` with its log; `q5.py`, `q5b.py`, `q5.log`; the programs
`s5_*.py` for the tables with their logs; `errata_diff.py` with its log; `s5_f6.py` with its log; small scripts that print places of the text; `hashes5.txt`;
`SHA256.txt`. Read as data, hashes above or here: `verification2/paper-stage4a-check.md`
b685e6b58918d97303e13898526498cf295ed5667b4033ea4112c5a76ce1324f and its zip
8c3c0689f6c1bf11e18eb95998e76ab9a44e1e451544797e0ceb887ed6a01086; `verification2/paper-stage4-check.zip`
29db5c099dd09c58a68335231f621bd0914f9355d890720dc53c4b220f5605e9; `solvers/integer-ranges.md` version 4 (hash in Section 3): its head and its Section 16.7,
to see that the comparison which the paper cites is there; the rest of its Section 16 is not checked by me.
