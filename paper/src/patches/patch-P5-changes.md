# patch-P5-changes.md : version gaps (patch P5)

Written by a helper of the reductions agent, 19 November 2026. Base: `/tmp/paper-base2`. Source of every new sentence: the table of versions of Verifier 2, `verification2/version-coverage.md`, version 1, 17,777 bytes, sha256 6d96e0841eec3fc467429983084ef50e25c04c1b764ef04308b0e02d1c6cd96c (files: `verification2/version-coverage.zip`, sha256 04381ea21c3eb520dde872ad1cd81467c776d96b38b322add06ab432bdd7c230; read completely, with `NOTES.md`, `vc_diff_summary.log`, `vc_zips*.log` and `rows.json` of the zip). Also read: `verification2/paper-stage1-check.md` (Section 6), `verification2/paper-stage2-check.md` (Sections 1.1, 1.2, 2.1, 5), and the heads of the reports named below.

Deliverables: `patch-P5.py` (30 rep calls: aA 6, aD 1, aE 6, aF1 7, aF2 3, aH 2, aI 4, s10 1), `patch-P5-other.py` (16 rep calls: aB 3, aC 2, aG 6, s7 1, aJ-tpl-0 1, aJ-tpl-3 1, aJ-tpl-4 2; and one appended row in `checks/paper_sources.txt`), `s9-91-final.tex` (the paragraph "Reports that read an earlier version", two paragraphs), this file.

Places found: 67 in all = 46 places changed by a rep call + 1 paragraph of Section 9 replaced + 20 entries examined and left unchanged (Section 2 below; an entry groups the lines of one paragraph or of one kind).

Test (fresh copy `/tmp/paper-P5-test`): both patches applied without a failed assertion; `s9-91-final.tex` spliced in place of line 91 of `s9-status.tex`; `python3 checks/gen_aJ.py && python3 checks/gen_aJ_docs.py` run (in the test copy only, the check of `gen_aJ.py` that stops with "a report that the text calls absent is now in the folder" was commented out: `designs/treecheck2p-W-range.md` and `verification2/checker-W-range-scan.md` are in the folder now); build with tectonic: 0 Overfull, 0 undefined, 300 pages (the base builds to 295 pages, also with Appendix J regenerated). Checked in addition, read only: every old string of both patches occurs exactly once in the author's working copy `/home/factory-user/work/hats/paper` (19 November, about 00:05 UTC), none of them lies inside an old string of `patch-P1.py`, `patch-P2.py`, `patch-P3.py` or `patch-P3-s7.py`, and both patches apply without a failed assertion to a scratch copy to which `patch-P1.py`, `patch-P2.py` and `patch-P3.py` had been applied first.

Conventions of the new sentences: "identical" only where the table says identical; "n places" with the kind of the places as the table gives them; "not comparable" with what the table names as cover; the sha256 of the table in the short form of the surrounding text (full in aA, aF1, aF2; 8 digits in aG; no hash in aC, s7 and the templates of Appendix J, where the appendix prints only hashes that its generator computes).

## 1. The places that are changed

Each entry: place in the base (file and line), kind, document and report, the row of the version table, the old text (as it stands in the base), the new text. For the files of `patch-P5-other.py` the old sentence is given in full, so that a change can be merged by hand.

### 1.1 patch-P5.py

**A1a. aA-descent.tex:162** (replace)

- Document: reductions/d6-shallow-addenda.md, Section 4.3 (Lemma S0). Report: verification2/structure-theorem-check.md (read version 2).
- Version table: Section 1, row structure-theorem-check: "4.3 (Lemma S0, Proposition R3): 14 places; Lemma S0 with its proof identical".
- Old:

  > (on version 2 of the addenda; by the report named next, statement and proof of the lemma are the same byte for byte in the present text version 10).

- New:

  > (on version 2 of the addenda; by the report named next, statement and proof of the lemma are the same byte for byte in the present text version 10, and the table of versions of Verifier 2, \file{verification2/version-coverage.md}, version 1, sha256 \sha{6d96e0841eec3fc467429983084ef50e25c04c1b764ef04308b0e02d1c6cd96c}, Section 1, finds Lemma S0 with its proof identical in a comparison word by word).

**A1b. aA-descent.tex:162** (addition (no sentence on this gap in this paragraph before; it was only in Section 9))

- Document: solvers/README.md (L1, L2, L5). Report: verification2/overview-audit.md (read the version of 49,638 bytes on 11 November).
- Version table: Section 4, row overview-audit: "The statements L1, L2, L5 of the README with their proofs are identical in the present file (paper-stage1-check.md, Section 6)".
- Old:

  > The hypothesis of (d), the example of Remark~\ref{rem:A:gap1} and the places where (d) is used:

- New:

  > The audit named above read \file{solvers/README.md} in a version of 49,638 bytes; by a comparison of Verifier 2 the paragraphs L1, L2 and L5 with their proofs are identical in the present file (\file{verification2/paper-stage1-check.md}, Section 6; the table of versions, Section 4). The hypothesis of (d), the example of Remark~\ref{rem:A:gap1} and the places where (d) is used:

**A2. aA-descent.tex:256** (addition (pointer))

- Document: solvers/README.md (L2, L5). Report: verification2/overview-audit.md.
- Version table: Section 4, row overview-audit (as A1b).
- Old:

  > Section 5, item 3, sha256 \sha{abdb089fc62e6f7b062489bd9c5ba26d55d01d0276053cdc71e3cd6b5a87ce30}.

- New:

  > Section 5, item 3, sha256 \sha{abdb089fc62e6f7b062489bd9c5ba26d55d01d0276053cdc71e3cd6b5a87ce30}. For the version of \file{solvers/README.md} that the audit read, and its comparison with the present file, see the provenance of Lemma~\ref{lem:pairfree}.

**A3. aA-descent.tex:304** (addition (the paragraph named text version 10 and the report, and not the version that the report read))

- Document: reductions/d6-shallow-addenda.md, Section 4.13 (Lemma O). Report: verification2/omega-check.md (read version 9, then the diff 9 to 10, its Section 8a).
- Version table: Section 1, row omega-check: "4.13: the report read version 9 and then the diff of version 9 to 10 (its Section 8a). Version 10 is the present text."; Section 4, row "addenda, version 9": "the report read the diff to version 10 itself".
- Old:

  > with the remark that the exchange $s=1$ is a symmetry of $H_d$ as well.

- New:

  > with the remark that the exchange $s=1$ is a symmetry of $H_d$ as well. The report read text version 9 of the addenda and then the differences between version 9 and version 10, which is the present text (its Section 8a: ``No statement changed against version 9''; Lemma O with its proof is among the parts that it found ``word for word the same''). Verifier 2 does not hold version 9, and its table of versions names that Section 8a as what covers this (\file{verification2/version-coverage.md}, Sections 1 and 4).

**A4. aA-descent.tex:438** (replace (citation added))

- Document: reductions/d6-light.md, Section 1 (Lemma 1). Report: verification2/d6-light-check.md (read version 4).
- Version table: Section 1, row d6-light-check: "1 (Lemma 1, the counting): identical".
- Old:

  > the 220 words are identical (\file{verification2/paper-stage1-check.md}, Section 6, sha256 \sha{ffdc40f81888a7792db0c2655c369b94b58737c12c61e8d6ae53327c1a50e336}).

- New:

  > the 220 words are identical (\file{verification2/paper-stage1-check.md}, Section 6, sha256 \sha{ffdc40f81888a7792db0c2655c369b94b58737c12c61e8d6ae53327c1a50e336}; the same result is in its table of versions, \file{verification2/version-coverage.md}, Section 1).

**A5. aA-descent.tex:469** (replace (citation added))

- Document: reductions/corollary-S9.md, Section 4 (Lemma L7). Report: verification2/corollary-S9-check.md (read version 1).
- Version table: Section 1, row corollary-S9.md: "1, 2, 3, 4 (Lemma I, Lemma N, Proposition S9a, Lemma L7, Corollary S9): identical".
- Old:

  > the 310 words are identical (\file{verification2/paper-stage1-check.md}, Section 6).

- New:

  > the 310 words are identical (\file{verification2/paper-stage1-check.md}, Section 6; the same result is in its table of versions, \file{verification2/version-coverage.md}, Section 1).

**D1. aD-topblind.tex:522** (replace (the paragraph named Section 8a without saying what it is))

- Document: reductions/d6-shallow-addenda.md, Section 4.13. Report: verification2/omega-check.md (read version 9, then the diff 9 to 10).
- Version table: Section 1, row omega-check; Section 4, row "addenda, version 9": "the report read the diff to version 10 itself".
- Old:

  > Verified by Verifier 2, \file{verification2/omega-check.md}, Sections 3, 7 and 8a.

- New:

  > Verified by Verifier 2, \file{verification2/omega-check.md}, Sections 3, 7 and 8a: the report read text version 9 of the source and then, in its Section 8a, the differences between version 9 and version 10, which is the present text (``No statement changed against version 9''). Verifier 2 does not hold version 9; its table of versions lists it as not comparable and names that Section 8a as what covers it (\file{verification2/version-coverage.md}, version 1, sha256 \sha{6d96e084\ldots d96c}, Sections 1 and 4).

**E1. aE-twotop.tex:145** (replace; [GAP 1] of Appendix E: CLOSED)

- Document: reductions/d6-shallow-addenda.md, Sections 4.2, 4.3, 4.4, 4.5, 4.7. Report: verification2/shallow-addenda-check.md (version 1), structure-theorem-check.md (versions 2, 3, 4), addenda-v5-check.md (version 5).
- Version table: Section 1, rows shallow-addenda-check, structure-theorem-check, addenda-v5-check; Section 2, places 1 and 2; Section 0, point 1.
- Old:

  > The mark is narrowed by a comparison of the texts that Verifier 2 made in its check of the second stage of this paper (\file{verification2/paper-stage2-check.md}, sha256 \sha{5f08fda3\ldots 4a55}, Section 2.1): Section 4.2, version 1 against text version 10, has two insertions (a parenthesis that $P'$ need not be pair-free, and a program name); Section 4.4, version 2 against 10, is identical; Section 4.3 differs in 14 places, and Lemma S0 is identical. The complete table of versions of that agent was not finished when this draft was closed.

- New:

  > The mark is closed by the table of versions of Verifier 2 (\file{verification2/version-coverage.md}, version 1, sha256 \sha{6d96e084\ldots d96c}, Sections 1 and 2; its first comparisons were in \file{verification2/paper-stage2-check.md}, sha256 \sha{5f08fda3\ldots 4a55}, Section 2.1). Verifier 2 compared each of these sections, in the version that its report read, with the present text, word by word. Section 4.2 (Theorem R, Corollary R1), version 1 against the present text: two insertions, a parenthesis that $P'$ need not be pair-free, with Lemma S0, and a program name. Section 4.3 (Lemma S0, Proposition R3), version 2 against the present text: 14 places; Lemma S0 with its proof is identical; the other places are the correction of ``orbit'' to ``image of one of four nodes'', class (i) with the image plane (24 and 72 nodes), a remark on the tree file, a paragraph ``Further checks'' and measured values. Section 4.4 (Theorem W), version 2 against the present text: identical. Section 4.5, version 2 against the present text: 6 places (a pointer, list tables, numbers). From version 5 on, Sections 4.2 to 4.5 are identical to the present text. Section 4.7 (Proposition T, Proposition R4, Theorem W2), version 3 against the present text: 17 places; version 4 against it: 5 places (status; the word ``complementary''; the insertion ``and $\kappa_\gamma$, $\kappa'_\gamma$ have different types'' in rule (g3); ``such planes exist''); version 5 against it: 2 status words. In two of these places a verified statement reads differently now than in the version that the report read, and each was read later in its new form: rule (g3) (provenance of Proposition~\ref{prop:T}) and the classes of Proposition~\ref{prop:R3} (its provenance). The result of the table is that no difference between the versions read and the present text touches a verdict.

**E2. aE-twotop.tex:265** (replace; [GAP 2] of Appendix E: CLOSED for the data files (programs of other agents in the archive were not compared))

- Document: reductions/d6-code-logs.zip. Report: verification2/structure-theorem-check.md (archive "version 10", sha256 ba16e90e).
- Version table: Section 3, row reductions/d6-code-logs.zip; Section 5, second item.
- Old:

  > The mark is narrowed: in its check of the second stage of this paper (\file{verification2/paper-stage2-check.md}, Section 2.1) Verifier 2 states that its nodes are the lines of \file{typeB_universal.txt}, \file{typeB_orbit_reps.txt} and \file{twisted_nodes.txt} of the archive that is in the folder now.

- New:

  > The mark is closed for the data files. By its table of versions (\file{verification2/version-coverage.md}, Section 3) Verifier 2 holds three unpacked copies of the archive, and \file{typeB_universal.txt}, \file{typeB_orbit_reps.txt} and \file{twisted_nodes.txt} are identical in them to the members of the archive that is in the folder now; the files that differ are a README file, \file{pbb.cpp} in one copy, and a program for list facts with its three logs in one copy. The nodes of its own programs are the lines of the present files (\file{verification2/paper-stage2-check.md}, Section 2.1). Programs of other agents inside the changed archives were not compared line by line (Section 5 of the table).

**E3. aE-twotop.tex:306** (addition (one of the five places of Section 2 of the table))

- Document: reductions/d6-shallow-addenda.md, Section 4.3 (Proposition R3, the classes). Report: verification2/structure-theorem-check.md (read version 2).
- Version table: Section 2, place 2: "orbit" was corrected to "image of one of four nodes" after structure-theorem-check, at my remark. The paper states it in the corrected form (Computation E.11), which I computed again in paper-stage2-check.md.
- Old:

  > was taken into version 3 of the source and is the bracket after Computation~\ref{comp:E:classes}.

- New:

  > was taken into version 3 of the source and is the bracket after Computation~\ref{comp:E:classes}. So the classes read differently now than in the version 2 that the report read: ``orbit'' was corrected to ``image of one of four nodes''. This paper states them in the corrected form, and Verifier 2 computed Computation~\ref{comp:E:classes} again in this form in its check of the second stage of this paper (\file{verification2/version-coverage.md}, Section 2, place 2; \file{verification2/paper-stage2-check.md}, Section 2.1). The other differences between version 2 and the present text of Section 4.3 are listed at the mark [GAP 1] in the provenance of Theorem~\ref{thm:R}.

**E4. aE-twotop.tex:401** (replace (one of the five places of Section 2 of the table; the old sentence was weaker than what the table lists))

- Document: reductions/d6-shallow-addenda.md, Section 4.7 (Proposition T, rule (g3)). Report: verification2/structure-theorem-check.md (versions 3, 4); addenda-v5-check.md (version 5).
- Version table: Section 1, rows structure-theorem-check and addenda-v5-check (4.7); Section 2, place 1.
- Old:

  > \file{verification2/addenda-v5-check.md}, Section 1, confirms by a comparison of the texts that version 5 changes no proof step of Section 4.7).

- New:

  > \file{verification2/addenda-v5-check.md}, Section 1, compares version 3 with version 5 paragraph by paragraph: six paragraphs differ, ``none in a proof step''). One of the six is rule (g3): the words ``and $\kappa_\gamma$, $\kappa'_\gamma$ have different types'' were inserted in version 5, after the first report, as a wording point of Verifier 2. In the words of its table of versions, the rule ``is used in the proof only for classes of different types; the insertion narrows the rule to what its proof shows''; the rule was read in the new form in \file{verification2/addenda-v5-check.md}, Section 1, and as rule (g3) of this paper in \file{verification2/paper-stage2-check.md} (\file{verification2/version-coverage.md}, Section 2, place 1). Between version 5 and the present text, Section 4.7 differs in two status words (the same table, Section 1).

**E5. aE-twotop.tex:517** (replace; [GAP 3] of Appendix E: CLOSED)

- Document: reductions/level7-w2.md (Section 5) and reductions/level7-w2.zip. Report: verification2/level7-w2-check.md (read version 1; archive sha256 45a52145).
- Version table: Section 1, row reductions/level7-w2.md: "0, 1, 3, 4: identical. 2 (Lemma R2_7): 9 places ... 5: 2 (two pointers to the addenda and to max H_4). 6: 6 (status)"; Section 3, row reductions/level7-w2.zip.
- Old:

  > Verifier 2 compared version 1 of the source with version 2 (Sections 0, 1, 3 and 4 identical) and read all 131 trees again with its checker \file{treechk6}: 131 of 131 closed, no invalid entry, 3{,}063 inner nodes and 81{,}301 leaves, and every stream with the byte count and the sha256 of the manifest of the archive that is in the folder now.

- New:

  > Verifier 2 read all 131 trees again with its checker \file{treechk6}: 131 of 131 closed, no invalid entry, 3{,}063 inner nodes and 81{,}301 leaves, and every stream with the byte count and the sha256 of the manifest of the archive that is in the folder now. The mark is closed by its table of versions (\file{verification2/version-coverage.md}, Sections 1 and 3). Of the source, version 1 against version 2: Section 5, from which the two propositions of this section are taken, differs in 2 places, two pointers (to the addenda and to $\max H_4$); Sections 0, 1, 3 and 4 are identical; Section 2 differs in 9 places, in which the proof of Lemma R2$_7$ is written out (see Appendix~\ref{app:I}), and Section 6 in 6 places (status). Of the archive: 14 of the 20 files of the copy of Verifier 2 are identical to the present members, among them the node files and \file{manifest.txt}; the files that differ are a README file, the checksums, and one program with two logs of the author's check of Theorem R; and the run of 18 November named above used the present archive.

**E6. aE-twotop.tex:567** (addition)

- Document: the three marks of Appendix E. Report: (as E1, E2, E5).
- Version table: Sections 1 and 3.
- Old:

  > (5) The points marked [GAP 1] to [GAP 3] concern the versions of the documents and archives that the reports name; none of them concerns a step of a proof.

- New:

  > (5) The points marked [GAP 1] to [GAP 3] concern the versions of the documents and archives that the reports name; none of them concerns a step of a proof. By the table of versions of Verifier 2, [GAP 1] and [GAP 3] are closed, and [GAP 2] is closed for the data files that its computations read; the marks say what the table found.

**F1a. aF1-pairs-QD.tex:462** (replace; [GAP 1] of Appendix F1: NARROWED)

- Document: structure/universal-nodes-D.md (version 3). Report: verification2/theorem-D-check.md (read versions 1 and 2).
- Version table: Section 1, row structure/universal-nodes-D.md.
- Old:

  > the note in the folder is version 3 \textbf{[GAP 1]} (see the provenance paragraph after Remark~\ref{rem:F1:D}).

- New:

  > the note in the folder is version 3 \textbf{[GAP 1]}. The mark is narrowed to Section 4 of the note, which holds these checks of the structure agent (see the provenance paragraph after Remark~\ref{rem:F1:D}).

**F1b. aF1-pairs-QD.tex:516** (replace)

- Document: structure/universal-nodes-D.md and structure/universal-nodes-D.zip. Report: verification2/theorem-D-check.md.
- Version table: Section 3, row structure/universal-nodes-D.zip: "The six node files *.nodes.txt are identical in all three and in the present archive".
- Old:

  > The report of Verifier 2 was written for versions 1 and 2 of the source note \textbf{[GAP 1]}; the three node files have the sha256 values that the report names.

- New:

  > The report of Verifier 2 was written for versions 1 and 2 of the source note \textbf{[GAP 1]} (narrowed; see the provenance paragraph after Remark~\ref{rem:F1:D}); the three node files have the sha256 values that the report names, and by the table of versions of Verifier 2 the six node files of the archive are identical in its three unpacked copies and in the archive that is in the folder now (\file{verification2/version-coverage.md}, Section 3).

**F1f. aF1-pairs-QD.tex:551** (addition: the gap of Section 4.12 of the addenda, stated at the provenance of Theorem D (OPEN))

- Document: reductions/d6-shallow-addenda.md, Section 4.12 (Corollary S7, (T178), rule (L)). Report: verification2/theorem-D-check.md, Section 6a (read version 8).
- Version table: Section 1, row theorem-D-check (Section 6a): "4.12 (Corollary S7, (T178), rule (L)): not comparable"; Section 4, row "addenda, version 8"; Section 0, point 3.
- Old:

  > (version 23), link I, row 7.

- New:

  > (version 23), link I, row 7. Section 4.12 of the addenda (Corollary S7, statement (T178), rule (L)) was read by Verifier 2 in version 8 only (\file{verification2/theorem-D-check.md}, Section 6a). Verifier 2 does not hold version 8, and of the present version 10 its table of versions says: ``Section 4.12 of version 10 has not been read by me as a text'' (\file{verification2/version-coverage.md}, version 1, Sections 1 and 4). This gap is open. It does not concern the source of the theorem, which is the note of the structure agent. For the content of Section 4.12 in this paper the table names statement (T178) and Lemma~\ref{lem:H:4725} of Appendix~\ref{app:H}, verified in the second stage of the check of this paper, and Theorem~\ref{thm:D} with rule (L) in this appendix, which belongs to the third stage; no report of the third stage was in the folder when this was written.

**F1c. aF1-pairs-QD.tex:551** (replace; [GAP 1] of Appendix F1: NARROWED (open: the changed text of Section 4 of the note is a statement of its author only))

- Document: structure/universal-nodes-D.md (version 3) and structure/universal-nodes-D.zip. Report: verification2/theorem-D-check.md (read versions 1 and 2; archives 97c1462e, cb822463).
- Version table: Section 1, row structure/universal-nodes-D.md: "1, 2, 3, 5, 6, 8, 9: identical. 4 (the author's checks of the enumeration): 11 places (the second enumeration completed for all g; tests on real orbits). 7 (open questions): 4. The definition of kind D, Theorem D and its proof are in the identical sections."; Section 3, row structure/universal-nodes-D.zip.
- Old:

  > What remains open: no report of Verifier 2 names version 3, and the changed sentence of Section 4, which is used in the evidence of Computation~\ref{comp:F1:Denum}, was not read by Verifier 2. The archive in the folder is also later than the archive that Verifier 2 read; the three node files have the same sha256 values.

- New:

  > The mark is narrowed by the table of versions of Verifier 2 (\file{verification2/version-coverage.md}, Sections 1 and 3), which compares version 2, the later of the two versions that the report read, with the present version 3, word by word: Sections 1, 2, 3, 5, 6, 8 and 9 are identical, and ``the definition of kind D, Theorem D and its proof are in the identical sections''; Section 4 (the author's checks of the enumeration) differs in 11 places (the second enumeration completed for all $g$; tests on real orbits), and Section 7 (open questions) in 4. What remains open: the changed text of Section 4, which is used in the evidence of Computation~\ref{comp:F1:Denum}, is a statement of the structure agent; the table lists these places and gives no verdict on them. The archive in the folder is also later than the archives that Verifier 2 read. By the same table the six node files are identical in its three unpacked copies and in the present archive; between its first copy and the present archive 10 files differ (the README file, the checksums, the three index files, the three tables, one log and one script), and between its second copy and the present archive 2 (the README file and the checksums).

**F1d. aF1-pairs-QD.tex:587** (replace; [GAP 4] of Appendix F1: OPEN (not comparable))

- Document: designs/kindD-tree-rules.md (version 2). Report: verification2/theorem-D-check.md, Section 7 (read the first version, sha256 37d86c79).
- Version table: Section 1, row designs/kindD-tree-rules.md; Section 4, last row.
- Old:

  > Limit: Verifier 2 checked rule (L) in an earlier version of the designs agent's note than the one in the folder \textbf{[GAP 4]}.

- New:

  > Limit: Verifier 2 checked rule (L) in an earlier version of the designs agent's note than the one in the folder \textbf{[GAP 4]}; the two versions cannot be compared, and the provenance paragraph of Lemma~\ref{lem:ruleL} says what covers this.

**F1e. aF1-pairs-QD.tex:595** (replace; [GAP 4] of Appendix F1: OPEN (not comparable), and the gap of Section 4.12 of the addenda stated for rule (L) (OPEN))

- Document: designs/kindD-tree-rules.md (version 2); reductions/d6-shallow-addenda.md, Section 4.12. Report: verification2/theorem-D-check.md, Sections 7 and 6a.
- Version table: Section 1, row designs/kindD-tree-rules.md: "first version (37d86c79), not held; the report names the present hash and says that Section 7 of the present text was not read as a text | rule (L) and the rules of the trees are verified in the report by my own proofs (its Sections 7, 7a, 7b)"; Section 4, rows "addenda, version 8" and "first versions of kindD-tree-rules.md and theoremE-trees.md": "no verdict rests on their wording".
- Old:

  > The report states the rule and its proof in its own words, and it gives the numbers of children for each node that are stated in Computation~\ref{comp:F1:children}.

- New:

  > The report states the rule and its proof in its own words, and it gives the numbers of children for each node that are stated in Computation~\ref{comp:F1:children}. The mark stays open: Verifier 2 does not hold the first version of the note (sha256 \sha{37d86c79\ldots baba} by its report), so that the two versions cannot be compared, and its report says that Section 7 of the present note was not read as a text. By its table of versions no verdict rests on the wording of the note: ``rule (L) and the rules of the trees are verified in the report by my own proofs'' (its Sections 7, 7a and 7b; \file{verification2/version-coverage.md}, Sections 1 and 4). The restatement in Section 4.12 of the addenda has a gap of the same kind, which is open as well: Verifier 2 read that section in version 8 only (Section 6a of its report), it does not hold version 8, and of the present version 10 its table says: ``Section 4.12 of version 10 has not been read by me as a text.'' For rule (L) the table names as cover the check of this appendix in the third stage of the check of this paper; no report of that stage was in the folder when this was written. The proof of Lemma~\ref{lem:ruleL} is written out in this appendix.

**F1g. aF1-pairs-QD.tex:614** (addition (file list of the appendix))

- Document: verification2/version-coverage.md. Report: -.
- Version table: -.
- Old:

  > \item \file{verification2/S0-hypothesis-check.md} (37{,}732 bytes):

- New:

  > \item \file{verification2/version-coverage.md} (version 1; 17{,}777 bytes):\\ \sha{6d96e0841eec3fc467429983084ef50e25c04c1b764ef04308b0e02d1c6cd96c}
  > \item \file{verification2/S0-hypothesis-check.md} (37{,}732 bytes):

**F2a. aF2-pairs-EF.tex:417** (replace; [GAP 1] of Appendix F2: CLOSED)

- Document: structure/theorem-E-logs.zip. Report: verification2/theorem-E-check.md (archive sha256 84f41403).
- Version table: Section 3, row structure/theorem-E-logs.zip: "84f41403; I hold the archive | 19 of 20 members identical; the checksum file changed; 2 members added".
- Old:

  > \textbf{[GAP 1]} The archive \file{structure/theorem-E-logs.zip} in the shared folder is not the file whose sha256 the verifying report lists.

- New:

  > \textbf{[GAP 1]} The archive \file{structure/theorem-E-logs.zip} in the shared folder is not the file whose sha256 the verifying report lists. The mark is closed by the table of versions of Verifier 2 (\file{verification2/version-coverage.md}, Section 3): Verifier 2 holds the archive that its report read; 19 of its 20 members are identical to members of the present archive, the checksum file changed, and 2 members were added.

**F2b. aF2-pairs-EF.tex:581** (replace; [GAP 3] of Appendix F2: OPEN (the table names the archive and gives no comparison of its members))

- Document: structure/theorem-R-nodes.zip (member logs_step4.txt). Report: verification2/theorem-F-v3-diff.md (archive sha256 0307e2ce).
- Version table: Section 3, row structure/theorem-R-nodes.zip: "kind R; not in the chain of the paper".
- Old:

  > the copy of that archive in the shared folder is not the file whose sha256 the note \file{verification2/theorem-F-v3-diff.md} lists.

- New:

  > the copy of that archive in the shared folder is not the file whose sha256 the note \file{verification2/theorem-F-v3-diff.md} lists. The mark stays open: the table of versions of Verifier 2 names this archive among the archives that changed and gives no comparison of its members; it says of it: ``kind R; not in the chain of the paper'' (\file{verification2/version-coverage.md}, Section 3). That note read the log ``as data only'', and the statement on the 768 triples is given in this appendix in the form of the enumeration of Verifier 2 (Computation~\ref{comp:F2:Flists}, evidence).

**F2c. aF2-pairs-EF.tex:637** (addition (Table of files of the appendix))

- Document: verification2/version-coverage.md. Report: -.
- Version table: -.
- Old:

  > \file{verification2/theorem-E-check-code.zip}&176,367&

- New:

  > \file{verification2/version-coverage.md} (version 1)&17,777&\sha{6d96e0841eec3fc467429983084ef50e25c04c1b764ef04308b0e02d1c6cd96c}\\
  > \file{verification2/theorem-E-check-code.zip}&176,367&

**H1. aH-level6.tex:48** (addition)

- Document: reductions/corollary-S9.md (version 2). Report: verification2/corollary-S9-check.md (read version 1).
- Version table: Section 1, row reductions/corollary-S9.md: "1, 2, 3, 4 (Lemma I, Lemma N, Proposition S9a, Lemma L7, Corollary S9): identical. 0: 6 places (decimals, '=' replaced by '<'). 5: 13 (the inserted 'Remark (Verifier 2)'; decimals). 6: 4 (status).".
- Old:

  > Sections 1, 2, 3 and 4 are identical''.

- New:

  > Sections 1, 2, 3 and 4 are identical''. Its table of versions (\file{verification2/version-coverage.md}, version 1, sha256 \sha{6d96e084\ldots d96c}, Section 1) has the same result for these four sections, which hold Lemma I, Lemma N, Proposition S9a, Lemma L7 and Corollary S9, and lists the differences of the other sections: 6 places in Section 0 (decimals, and the sign $=$ replaced by $<$), 13 in Section 5 (the inserted ``Remark (Verifier 2)''; decimals) and 4 in Section 6 (status).

**H2. aH-level6.tex:231** (addition: the gap of Section 4.12 of the addenda, stated at the provenance of statement (T178) and of the lemma on two restrictions with a kind (OPEN); versions 7 and 8 not comparable)

- Document: reductions/d6-shallow-addenda.md, Sections 4.11 (Corollary S6) and 4.12 (Corollary S7, (T178), rule (L)). Report: verification2/universal-nodes-check.md, Section 6.3 (read version 7); verification2/theorem-D-check.md, Section 6a (read version 8).
- Version table: Section 1, rows addenda-v6-check/universal-nodes-check ("4.11: 82 places, 5,061 words ... Version 7 ... is not comparable") and theorem-D-check ("4.12: not comparable"); Section 4, rows "addenda, version 7" and "addenda, version 8"; Section 0, point 3.
- Old:

  > (Sections 6.3 and 6a of the two reports; the present text is version 10).

- New:

  > (Sections 6.3 and 6a of the two reports; the present text is version 10). Verifier 2 does not hold the versions 7 and 8, and its table of versions lists both as not comparable (\file{verification2/version-coverage.md}, Sections 1 and 4). For Section 4.11 it compared version 6 with the present text: 82 places with 5{,}061 words differ, because the section was rewritten in version 7 around Corollary S6. Section 4.12 (Corollary S7, statement (T178), rule (L)) was new in version 8, and of it the table says: ``Section 4.12 of version 10 has not been read by me as a text.'' This gap is open; it is the one section of which the table says so. What the table names as covering the two cases: this paper does not use Corollaries S6 and S7 as texts, and what it uses of the two sections is written out in the paper. Statement (T178) of Definition~\ref{def:T19}, Lemma~\ref{lem:H:4725} and Proposition~\ref{prop:S8Eb} were read by Verifier 2 in the form of this appendix in its check of the second stage of this paper (\file{verification2/paper-stage2-check.md}, Section 1.1, where the lemma and the proposition are among the statements verified as proofs and the definitions are found consistent with their use). Theorems~\ref{thm:PP}, \ref{thm:UV} and~\ref{thm:D} and rule (L) are in Appendix~\ref{app:F1}, for which the table names the third stage of that check; no report of the third stage was in the folder when this was written. That (T178) holds is a computation, Claim~\ref{C:trees4725}.

**I1. aI-level7.tex:18** (replace (the old sentence said less than the table lists: the proof of Lemma R2_7 was written out in version 2))

- Document: reductions/level7-w2.md (version 2) and reductions/level7-w2.zip. Report: verification2/level7-w2-check.md (read version 1); theorem-P-C1-check.md, Section 3 (diff).
- Version table: Section 1, row reductions/level7-w2.md; Section 2, place 5; Section 3, row reductions/level7-w2.zip.
- Old:

  > Version 2 makes the two changes of wording that the report asked for.

- New:

  > Version 2 makes the changes that the report asked for; by the table of versions of Verifier 2 (\file{verification2/version-coverage.md}, version 1, sha256 \sha{6d96e084\ldots d96c}, Sections 1 to 3) they are these. Sections 0, 1, 3 and 4 are identical in the two versions, word by word. Section 2 differs in 9 places: the proof of Lemma R2$_7$ ``by computation at four reference configurations'' with the transport argument is written out, where version 1 had ``checked for \dots\ random configurations''. Section 5 differs in 2 places (two pointers) and Section 6 in 6 (status). So the source of Lemma~\ref{lem:I:R27} reads differently now than in the version that the report read; the new argument was read as a difference in the report named next and is Lemma~\ref{lem:I:R27} of this appendix, which Verifier 2 verified in its check of the second stage of this paper (\file{verification2/paper-stage2-check.md}, Section 1.2). Of the archive, 14 of the 20 files of the copy of Verifier 2 are identical to the present members, among them the node files and \file{manifest.txt}; the files that differ are a README file, the checksums, and one program with two logs of the author's check of Theorem R.

**I2. aI-level7.tex:332** (addition)

- Document: reductions/d6-shallow-addenda.md (Section 4.3); reductions/d6-code-logs.zip. Report: verification2/structure-theorem-check.md.
- Version table: as E1, E2.
- Old:

  > these are the points marked [GAP 1] and [GAP 2] in Appendix E.

- New:

  > these are the points marked [GAP 1] and [GAP 2] in Appendix E, which the table of versions of Verifier 2 closes (the second for the data files); the differences that it found are listed there.

**I3. aI-level7.tex:397** (replace)

- Document: reductions/d6-shallow-addenda.md, Section 4.2 (Corollary R1). Report: verification2/shallow-addenda-check.md (read version 1).
- Version table: Section 1, row shallow-addenda-check: "4.2 (Theorem R, Corollary R1): 2 insertions (a parenthesis: 'P' need not be pair-free', with Lemma S0; a program name)".
- Old:

  > A limit of this evidence: that report is on version 1 of the addenda, which is now at version 10 (the point marked [GAP 1] in Appendix E).

- New:

  > That report is on version 1 of the addenda, which is now at version 10 (the point marked [GAP 1] in Appendix E). By the table of versions of Verifier 2, Section 4.2 of the present text differs from version 1 in two insertions, a parenthesis that $P'$ need not be pair-free and a program name (\file{verification2/version-coverage.md}, Section 1).

**I4. aI-level7.tex:436** (addition)

- Document: reductions/d6-shallow-addenda.md. Report: verification2/shallow-addenda-check.md, structure-theorem-check.md.
- Version table: as E1, E2.
- Old:

  > see the points marked [GAP 1] and [GAP 2] in Appendix E.

- New:

  > see the points marked [GAP 1] and [GAP 2] in Appendix E, where the differences between these versions and the present text are listed from the table of versions of Verifier 2.

**S10. s10-repro.tex:11** (addition (optional; no sentence on versions in Section 10 before))

- Document: earlier versions of internal documents. Report: verification2/version-coverage.md and .zip.
- Version table: head paragraph ("Where I do not hold the old version, I say so") and Section 6 (files of the zip: scripts and logs).
- Old:

  > they can only be produced again.

- New:

  > they can only be produced again. The earlier versions of internal documents that some verifying reports read are not files of the folder either: the comparisons with the present texts (Section~\ref{sec:status}, paragraph ``Reports that read an earlier version'') were made by Verifier 2 on its own copies, and the folder holds its table, its programs and its log of the places that differ (\file{verification2/version-coverage.md}, \file{verification2/version-coverage.zip}).

### 1.2 patch-P5-other.py (plain forms)

**B1. aB-inputs.tex:407** (addition (no sentence on this gap before))

- Document: literature/d4-lists.md (44,189 bytes). Report: verification2/d4list-source-check.md (read the text of 21,258 bytes).
- Version table: Section 1, row literature/d4-lists.md: "2.1 to 2.4: identical. 1: 3 places (who checked). 3: 9 small (pointers to the new 2.5). 2.5 is new (the kernel rule with a proof; my report had found the proof missing and gives one in its own Section 2.5). Verified now: the lemma of the present 2.5 ... is correct and its proof is complete; it is the statement that my report proves.".
- Old string of the rep call: `It read \file{d4canon2.cpp}.`
- Old sentence in full:

  > It read \file{d4canon2.cpp}.

- New sentence(s) in full:

  > It read \file{d4canon2.cpp}. The text of \file{literature/d4-lists.md} that this report read had 21{,}258 bytes; the file in the folder has 44{,}189. By the table of versions of Verifier 2 (\file{verification2/version-coverage.md}, version 1, sha256 \sha{6d96e084\ldots d96c}, Section 1), Sections 2.1 to 2.4 are identical, word by word; Section 1 differs in 3 places (who checked) and Section 3 in 9 small places (pointers); Section 2.5, the kernel rule with a proof, is new. The report had found that proof missing and gives one in its own Section 2.5; for its table Verifier 2 has now read the lemma of the present Section 2.5 and finds it correct and its proof complete.

**B2. aB-inputs.tex:550** (replace; stays OPEN (version 5 of the document of the second engine is not comparable))

- Document: literature/d5-engine.md (version 8, 68,301 bytes). Report: verification2/d5-engine-base-check.md (read version 5, 54,519 bytes); d5-engine-v4-check.md (read version 4).
- Version table: Section 1, rows literature/d5-engine.md; Section 4, row "d5-engine.md, version 5".
- Old string of the rep call: `The document has grown since.`
- Old sentence in full:

  > The document has grown since.

- New sentence(s) in full:

  > The document has grown since: the report read version 5 (54{,}519 bytes), and the folder has version 8 (68{,}301 bytes). Verifier 2 does not hold version 5, and its table of versions lists it as not comparable (\file{verification2/version-coverage.md}, Sections 1 and 4). For information it compared version 4, which its earlier report on the same engine read, with the present text: the four sections of that earlier report (4.4, 4.5, 4.6 and 5.4) are identical; of the sections of the later report, Sections 2, 3, 4.2 and 4.3 are identical, Section 4.1 differs in 3 places, Section 5.1 in 2, Section 5.2 in 7 and Section 5.3 in 3, and Section 5.5 is not in version 4; which of these places were already in version 5 it cannot say.

**B3. aB-inputs.tex:601** (addition; stays OPEN)

- Document: literature/d5-engine.md, Section 5.5 (list mode). Report: verification2/d5-engine-base-check.md (read version 5).
- Version table: Section 1, row d5-engine-base-check: "5.5 is not in version 4"; Section 4, row "d5-engine.md, version 5".
- Old string of the rep call: `is of a later version and ``has not been second-read''.`
- Old sentence in full:

  > By the author's statement the wording of that section ``on the roots under which an orbit is written'' is of a later version and ``has not been second-read''.

- New sentence(s) in full:

  > By the author's statement the wording of that section ``on the roots under which an orbit is written'' is of a later version and ``has not been second-read''. That section is Section 5.5 of the document; Verifier 2 read it in version 5, which it does not hold, so that it cannot compare what it read with the present text (\file{verification2/version-coverage.md}, Sections 1 and 4; see the paragraph ``For (C)'' of Section~\ref{sec:B:H5}).

**C1. aC-search.tex:640** (addition (one of the five places of Section 2 of the table; no sentence on this gap before))

- Document: reductions/d6-shallow-addenda.md, Section 4.9 (Proposition TB1, "Hypotheses made explicit"). Report: verification2/addenda-v5-check.md (read version 5); addenda-v6-check.md (read version 6).
- Version table: Section 1, rows addenda-v5-check ("4.9: 5 (status; the inserted paragraphs 'Hypotheses made explicit (version 6)' and 'List-free rules (version 6)', which are my points P1 and P2; tests T6, T7)") and addenda-v6-check ("Version 6 to 10: 4.5, 4.7, 4.8, 4.9 identical"); Section 2, place 4.
- Old string of the rep call: `and by the literature agent, who raised the same two points.`
- Old sentence in full:

  > Proposition~\ref{prop:TB1} with the statement (CERT$'_f$) and Remark~\ref{rem:C:TB1hyp} (1) to (5): \file{reductions/d6-shallow-addenda.md}, Section 4.9 (Proposition TB1 and the paragraph ``Hypotheses made explicit''); verified by Verifier 2, ``given (LM) and the condition named in point P1'', that is, node-locality (\file{verification2/addenda-v5-check.md}, Sections 2.3 and 2.4), and by the literature agent, who raised the same two points.

- New sentence(s) in full:

  > Proposition~\ref{prop:TB1} with the statement (CERT$'_f$) and Remark~\ref{rem:C:TB1hyp} (1) to (5): \file{reductions/d6-shallow-addenda.md}, Section 4.9 (Proposition TB1 and the paragraph ``Hypotheses made explicit''); verified by Verifier 2, ``given (LM) and the condition named in point P1'', that is, node-locality (\file{verification2/addenda-v5-check.md}, Sections 2.3 and 2.4), and by the literature agent, who raised the same two points. That report read version 5 of the addenda, and the paragraph ``Hypotheses made explicit'' is of version 6: it was added from the points of the report, so that the source of the proposition reads differently now than in the version that was verified. A later report of Verifier 2, which read version 6, says of the condition of point P1 that it is ``in the text as meant'' (\file{verification2/addenda-v6-check.md}, Section 5), and by the table of versions of Verifier 2 Section 4.9 is identical in version 6 and in the present version 10 (\file{verification2/version-coverage.md}, version 1, Section 1 and Section 2, place 4).

**C2. aC-search.tex:459** (addition (pointer))

- Document: reductions/d6-shallow-addenda.md, Section 4.9 (Lemma TB). Report: verification2/addenda-v5-check.md (read version 5).
- Version table: as C1.
- Old string of the rep call: `(\file{verification2/addenda-v5-check.md}, Sections 2.1 and 2.2;`
- Old sentence in full:

  > Verified by Verifier 2 (\file{verification2/addenda-v5-check.md}, Sections 2.1 and 2.2; also 20{,}000 completions of 500 top-complete nodes and 2{,}500 nodes that miss top-completeness, by two of its programs).

- New sentence(s) in full:

  > Verified by Verifier 2 (\file{verification2/addenda-v5-check.md}, Sections 2.1 and 2.2, on version 5 of the addenda, for which see the provenance of Proposition~\ref{prop:TB1}; also 20{,}000 completions of 500 top-complete nodes and 2{,}500 nodes that miss top-completeness, by two of its programs).

**G1. aG-trees.tex:141** (addition; [GAP 1] of Appendix G: CLOSED)

- Document: reductions/d6-light.md (head line "Version 7", change note version 8), Section 4a. Report: verification2/shallow-search-check.md (read versions 6 and 7); shallow-addenda-check.md (versions 7 and 8).
- Version table: Section 1, rows reductions/d6-light.md: shallow-search-check "Version 6 to present: 4a.1 to 4a.6, 4b.1, 4b.2, 4b.4 identical; ... Version 7 to present: 2 places in the whole document (86 words: the change note)"; shallow-addenda-check "7 and 8 (md5 275bbeca): present text".
- Old string of the rep call: `for version 8 see \textbf{[GAP 1]}.`
- Old sentence in full:

  > That report checked version 6 of \file{d6-light.md} in full and carried its verdict over to version 7 by a comparison of the lines, with the result that Section 4a is identical in the two versions; for version 8 see \textbf{[GAP 1]}.

- New sentence(s) in full:

  > That report checked version 6 of \file{d6-light.md} in full and carried its verdict over to version 7 by a comparison of the lines, with the result that Section 4a is identical in the two versions; for version 8 see \textbf{[GAP 1]}. The mark is closed by the table of versions of Verifier 2 (\file{verification2/version-coverage.md}, version 1, \sha{6d96e084}, Section 1): the present file is the text that \file{verification2/shallow-addenda-check.md} read as version 8; between version 6 and the present file Sections 4a.1 to 4a.6 are identical, word by word; and between version 7 and the present file 2 places of the whole document differ, 86 words, which are the change note.

**G2. aG-trees.tex:163** (replace (the old sentence is no longer true; and the comparison finds one place in Section 1.2))

- Document: reductions/d6-shallow-addenda.md, Sections 1.1 and 1.2 (rule (F), rule (G), Propositions A1, A2). Report: verification2/shallow-addenda-check.md (read version 1, 43,670 bytes).
- Version table: Section 1, row shallow-addenda-check: "1.1 identical. 1.2: 1 place (the explicit tau_N, my wording)".
- Old string of the rep call: `No report shows it by a comparison of the two texts.`
- Old sentence in full:

  > No report shows it by a comparison of the two texts.

- New sentence(s) in full:

  > Verifier 2 has now compared the two texts word by word (\file{verification2/version-coverage.md}, Section 1): Section 1.1 is identical, and Section 1.2 differs in one place, the explicit $\tau_N$, an insertion in the wording of Verifier 2.

**G3a. aG-trees.tex:200** (addition: the gap of Section 4.12 of the addenda at the provenance of rule (R) in a tree (OPEN; covered by the report's own proof))

- Document: reductions/d6-shallow-addenda.md, Section 4.12 ("Rule (R) inside a tree"). Report: verification2/theorem-D-check.md, Sections 6a and 7b (read version 8).
- Version table: Section 1, rows theorem-D-check (Section 6a) and designs/kindD-tree-rules.md; Section 4, row "addenda, version 8".
- Old string of the rep call: `that Section 4.12 is the same in version 10 is this statement of the author.`
- Old sentence in full:

  > By the header of the addenda, version 9 added Section 4.13 and version 10 changed Section 4.13 only; that Section 4.12 is the same in version 10 is this statement of the author.

- New sentence(s) in full:

  > By the header of the addenda, version 9 added Section 4.13 and version 10 changed Section 4.13 only; that Section 4.12 is the same in version 10 is this statement of the author. Verifier 2 does not hold version 8, and of the present version 10 its table of versions says: ``Section 4.12 of version 10 has not been read by me as a text'' (\file{verification2/version-coverage.md}, Sections 1 and 4). This gap is open. For rule (R) it is covered by the report itself, which proves the rule in its own words (its Section 7b, quoted above); in the words of the table, ``rule (L) and the rules of the trees are verified in the report by my own proofs''.

**G3b. aG-trees.tex:200** (replace (the author's statement is replaced by the comparison))

- Document: reductions/d6-shallow-addenda.md, Section 4.2 (Theorem R). Report: verification2/shallow-addenda-check.md (read version 1).
- Version table: Section 1, row shallow-addenda-check: "4.2 (Theorem R, Corollary R1): 2 insertions (a parenthesis: 'P' need not be pair-free', with Lemma S0; a program name)".
- Old string of the rep call: `by the header of the addenda, version 3 added one sentence to the proof of Theorem R after a remark of the verifier (author's statement).`
- Old sentence in full:

  > That report read version 1 of the addenda (43,670 bytes); by the header of the addenda, version 3 added one sentence to the proof of Theorem R after a remark of the verifier (author's statement).

- New sentence(s) in full:

  > That report read version 1 of the addenda (43,670 bytes); by a comparison of Verifier 2, Section 4.2 of the present text differs from version 1 in two insertions, a parenthesis that $P'$ need not be pair-free, with Lemma S0, and a program name (\file{verification2/version-coverage.md}, Section 1).

**G4. aG-trees.tex:379** (addition)

- Document: reductions/corollary-S9.md, Section 1 (fact (F3)). Report: verification2/corollary-S9-check.md (read version 1).
- Version table: Section 1, row reductions/corollary-S9.md: "1, 2, 3, 4 ...: identical".
- Old string of the rep call: `version 1 (\sha{379f6cdd}), which read version 1 of that file.`
- Old sentence in full:

  > (end of the sentence) ... and as fact (F3) of \file{reductions/corollary-S9.md}, version 2 (\sha{9be1baf6}), Section 1, verified in \file{verification2/corollary-S9-check.md}, version 1 (\sha{379f6cdd}), which read version 1 of that file.

- New text that replaces the old string:

  > version 1 (\sha{379f6cdd}), which read version 1 of that file; Section 1 is identical in the two versions (\file{verification2/version-coverage.md}, Section 1).

**G5. aG-trees.tex:612** (addition (table of the internal documents of the appendix))

- Document: verification2/version-coverage.md. Report: -.
- Version table: -.
- Old string of the rep call: `\path{verification2/S0-hypothesis-check.md}&2026-11-18&37{,}732&`
- Old sentence in full:

  > (table row) \path{verification2/S0-hypothesis-check.md}&2026-11-18&37{,}732&...

- New text that replaces the old string:

  > \path{verification2/version-coverage.md}&1&17{,}777&\texttt{6d96e0841eec3fc467429983084ef50e\allowbreak 25c04c1b764ef04308b0e02d1c6cd96c}\\
  > \path{verification2/S0-hypothesis-check.md}&2026-11-18&37{,}732&

**S7. s7-claims.tex:21** (addition; stays OPEN)

- Document: literature/d5-engine.md. Report: verification2/d5-engine-base-check.md (read version 5).
- Version table: Section 4, row "d5-engine.md, version 5".
- Old string of the rep call: `(the document has grown since, and the additions are unchecked)`
- Old sentence in full:

  > Verifier 2 verified the description of this engine in its state of 12 November 2026 (the document has grown since, and the additions are unchecked) and read its code; it compiled and ran nothing and did not re-examine the result table or the validation runs.

- New sentence(s) in full:

  > Verifier 2 verified the description of this engine in its state of 12 November 2026 (the document has grown since, and the additions are unchecked; Verifier 2 does not hold the version that it read, and its table of versions lists it as not comparable: Appendix~\ref{app:B}) and read its code; it compiled and ran nothing and did not re-examine the result table or the validation runs.

**J1. checks/aJ-tpl-0.tex:16** (addition (and one archive that the list of exceptions had left out))

- Document: the archives whose stated sha256 is that of an earlier state. Report: theorem-E-check, level7-w2-check, structure-theorem-check, theorem-D-check, theorem-F-v3-diff, corollary-S9-check.
- Version table: Section 0, point 4; Section 3, table of the data archives.
- Old string of the rep call: `\path{verification2/corollary-S9-check.md} for \path{reductions/corollary-S9.zip}.`
- Old sentence in full:

  > (end of the sentence that lists the exceptions) ... \path{verification2/corollary-S9-check.md} for \path{reductions/corollary-S9.zip}.

- New text that replaces the old string:

  > \path{verification2/corollary-S9-check.md} for \path{reductions/corollary-S9.zip}. One more exception of this kind is \path{verification2/theorem-F-v3-diff.md} for \path{structure/theorem-R-nodes.zip}. For the first five archives of this list Verifier 2 has compared the members of its own copies with the members of the present archives (\path{verification2/version-coverage.md}, Section 3; see the paragraph ``Reports that read an earlier version'' of Section~\ref{sec:status}): the data members that its computations read (node lists, children lists, trees) are identical, and the differences are README files, manifests, logs, tables and scripts. For \path{structure/theorem-R-nodes.zip} that table gives no comparison of the members, and it does not name \path{reductions/corollary-S9.zip}.

**J2. checks/aJ-tpl-3.tex:240** (addition)

- Document: reductions/d6-code-logs.zip; reductions/level7-w2.md and .zip. Report: verification2/structure-theorem-check.md; level7-w2-check.md.
- Version table: Section 3, rows reductions/d6-code-logs.zip and reductions/level7-w2.zip.
- Old string of the rep call: `the folder holds later states of both (Section~\ref{sec:J:conv}).`
- Old sentence in full:

  > The reports of Verifier 2 name earlier states of two archives: \path{verification2/structure-theorem-check.md} read \path{reductions/d6-code-logs.zip} in its ``version 10'', and \path{verification2/level7-w2-check.md} read version 1 of \path{reductions/level7-w2.md} and of its archive; the folder holds later states of both (Section~\ref{sec:J:conv}).

- New sentence(s) in full:

  > The reports of Verifier 2 name earlier states of two archives: \path{verification2/structure-theorem-check.md} read \path{reductions/d6-code-logs.zip} in its ``version 10'', and \path{verification2/level7-w2-check.md} read version 1 of \path{reductions/level7-w2.md} and of its archive; the folder holds later states of both (Section~\ref{sec:J:conv}). By the table of versions of Verifier 2 that is named there, the three node files of the first archive that its programs read are identical in its copies and in the present archive; of its copy of the second archive 14 of 20 files are identical to the present members, among them the node files and the manifest; and its run of 18 November on the 131 trees used the present archive.

**J3. checks/aJ-tpl-4.tex:10** (addition)

- Document: reductions/kindD-closures.zip (version 3). Report: verification2/theorem-D-check.md (archive sha256 657dd9b8).
- Version table: Section 3, row reductions/kindD-closures.zip: "two unpacked copies (944 and 961 files): nodes/, children.txt and all tree files identical to the present members; different: README, checksums, manifests, tables, to-do lists, one log, scripts".
- Old string of the rep call: `Verifier 2 did not unpack version 3 of that archive.`
- Old sentence in full:

  > Verifier 2 did not unpack version 3 of that archive.

- New sentence(s) in full:

  > Verifier 2 did not unpack version 3 of that archive for these runs. For its table of versions it compared its two unpacked copies of earlier states (944 and 961 files) with the present archive: the directory \texttt{nodes/}, the file \texttt{children.txt} and all tree files are identical to the present members, and the files that differ are the README file, checksums, manifests, tables, to-do lists, one log and scripts (Section~\ref{sec:J:conv}).

**J4. checks/aJ-tpl-4.tex:168** (addition)

- Document: reductions/corollary-S9.md (version 2). Report: verification2/corollary-S9-check.md (its script read version 1).
- Version table: Section 1, row reductions/corollary-S9.md: "0: 6 places (decimals, '=' replaced by '<'). 5: 13 (the inserted 'Remark (Verifier 2)'; decimals)"; Section 4 identical.
- Old string of the rep call: `(every number of Sections 0, 4 and 5 of version 1 of \path{reductions/corollary-S9.md}, in exact fractions)`
- Old sentence in full:

  > (part of item (2)) Verifier 2: \texttt{s9\_numbers.py} (every number of Sections 0, 4 and 5 of version 1 of \path{reductions/corollary-S9.md}, in exact fractions); ...

- New text that replaces the old string:

  > (every number of Sections 0, 4 and 5 of version 1 of \path{reductions/corollary-S9.md}, in exact fractions; in version 2, the present one, Section 4 is identical, and Sections 0 and 5 differ in decimals, in a sign $=$ replaced by $<$ and in an inserted remark, by the table of versions named in Section~\ref{sec:J:conv})

**S9. s9-status.tex:91** (the paragraph is replaced as a whole by `s9-91-final.tex`)

- Version table: Section 0 (four points), Section 2 (five places), Section 3, Section 4 (not comparable, with the cover of each), Section 5 (not done).
- Old: the paragraph that begins `\paragraph{Reports that read an earlier version.}` (one line of the base).
- New: the two paragraphs of `s9-91-final.tex`. Taken over from `s9-91-new.tex` of the other helper: the case of `solvers/README.md` (a report of the structure agent; checked against `structure/verification-solvers.md`, line 3). Its two other cases are reports of Verifier 2 and are stated from the table (the kernel rule of `d4-lists.md`: "verified now"; Proposition TB1: place 4 of Section 2).

## 2. Places found where nothing is changed (with the reason)

| place (base) | what the sentence says | document, report | version table | why unchanged |
|---|---|---|---|---|
| aA-descent.tex:113 | hint-framework.md, verified in overview-audit.md | `reductions/hint-framework.md`; `overview-audit` | Section 3: same file as read (by the hash that the report names) | no gap, and the paragraph has no sentence on one |
| aA-descent.tex:381 | "Verifier 2 states in omega-check.md, Section 1, that the file with the sha256 given here is the one of its audit" | `reductions/d6-feasibility.md`; `overview-audit`, `omega-check` | Section 3: same file | agrees with the table |
| aD-topblind.tex:212, 263, 401, 493, 527 | "omega-lower-bound.md, version 1 ... omega-check.md, version 2"; the value of the zip "is the one that Verifier 2 states in its report for the copy it used" | `structure/omega-lower-bound.md`; `omega-check` | Section 3: same file | no gap |
| aE-twotop.tex:409, 466, 540 | "the source has since version 4"; "new in its version 3"; "Section 5 (version 2)" | addenda 4.7; level7-w2.md | (covered at the marks [GAP 1], [GAP 3]) | statements on the history of the source, not on a gap of a report |
| aF1-pairs-QD.tex:60, 140, 359 | "(version 1)", "(version 2)", "(version 3)" of lift-lemma.md, universal-nodes-UV.md, universal-nodes-N2-N3.md; universal-nodes-check (version 3) | `universal-nodes-check` | Section 3: lift-lemma.md, universal-nodes-UV.md, universal-nodes-N2-N3.md are the files read | no gap |
| aF1-pairs-QD.tex:408 | Lemma on the invariance of kind D: "the three facts of the addenda, Section 4.12 ...; re-derived by Verifier 2 (theorem-D-check.md, version 3, Section 2)" | addenda 4.12; `theorem-D-check` | Section 4, row "addenda, version 8" | the gap of Section 4.12 is stated at Theorem D and at rule (L) (F1f, F1e); the lemma itself is re-derived in the report |
| aF2-pairs-EF.tex:166, 417 | "That report read version 1 of theorem-E.md in full and version 2 by its differences" | `structure/theorem-E.md`; `theorem-E-check` | Section 1: "1 (e7b7702d) and 2: present text" | agrees with the table |
| aF2-pairs-EF.tex:581 | theorem-F.md: report on version 1; version 2 by a word difference (runK-row-addenda); version 3 by theorem-F-v3-diff | `structure/theorem-F.md` | Section 1: "present text is version 3, read in theorem-F-v3-diff" | agrees with the table |
| aF2-pairs-EF.tex:599 | rule (L): designs/kindD-tree-rules.md, "see Lemma ruleL" | | | pointer; the gap is stated at the lemma (F1e) |
| aG-trees.tex:141 [GAP 2] and :163 | later reports cite d6-light-check.md for the rules (F), (D); that report checked version 4, which has no Section 4a | `reductions/d6-light.md`; `d6-light-check` | Section 1: d6-light-check read version 4 (Sections 0 to 4 and 6a compared) | not a gap between a report and the present text; the table confirms that the report read version 4 |
| aG-trees.tex:464, 468 | "verified in shallow-addenda-check.md on version 1 of the addenda (see the provenance paragraph of Section G:F)" | addenda 1.2 | Section 1: 1.2 has 1 place | pointer to the paragraph that G2 changes |
| aG-trees.tex:366 [GAP 3] | status lines of rule-P-record.md are older than the verification | `reductions/rule-P-record.md` | Section 3: same file as read | not a version gap |
| aH-level6.tex:78, 231 (first sentences) | "theorem-E-check.md, version 3, ... on version 2 of the note" (corollary-S8E.md) | `reductions/corollary-S8E.md` | Section 3: same file (version 2) | no gap |
| aH-level6.tex:147, 339 | "(corollary-S9-check.md, Sections 0 and 2 / 0 and 3, on version 1 of the note)"; corollary-S9-F-check "version 1 read in full, version 2 by a word-level difference" | `reductions/corollary-S9.md`, `corollary-S9-F.md` | Section 1: Sections 1 to 4 identical; corollary-S9-F.md: present text | covered by the first provenance paragraph of the appendix (H1), which names Sections 1 to 4 |
| aI-level7.tex:193 | theoremR_check_d.py, version 2 | | | a program of the author; the report says it was not run |
| aB-inputs.tex:182 [GAP 2], 419 [GAP 1], 545 [GAP 4], 603 [GAP 3] | documents that are out of date (overview, status board, the audit of the overview); a missing log | `proof-overview.md`, `STATUS.md`, `overview-audit` | Section 4: "The audit's other verdicts are on the overview of that day and were followed by the reports on the single documents" | not gaps between a report and the present source |
| aB-inputs.tex:89, 119, 191, 426 | d4list-source-check.md (version 3) named as a report | `literature/d4-lists.md` | Section 1, row d4-lists.md | the gap is stated once, in the evidence paragraph (B1) |
| aC-search.tex:85, 152, 173, 262, 358, 581 | split-bound-check, g13-check, overview-audit named as reports | `reductions/split-bound.md`, `structure/pruning-bounds.md`, `solvers/README.md` | Section 3: same files as read (for g13-check and split-bound-check) | no gap |
| aC-search.tex:672 to 701, 708 ([GAP 1], [GAP 4]); s7-claims.tex:38; s9-status.tex:26, 43 | which version of the PROGRAM was read; "identical by hash in the versions 4 to 7.3" | `d5glue.cpp` | not in the table (Section 5: programs) | versions of a program, statements of the structure agent and of the author of the program; list (b) |
| checks/aJ-tpl-3.tex:47 | "paper-kinds.md, Part B (... which version each report of Verifier 2 read)" | | | a source of figures |
| s9-status.tex:91 | the paragraph "Reports that read an earlier version" | | all | replaced by `s9-91-final.tex` |

## 3. List (a): places where the paper's present sentence said more than the table establishes, or something that the table contradicts

1. **aG-trees.tex:163** (Appendix G, rule (F)). Paper: "That Sections 1.1 and 1.2 are the same in version 10 is the statement of the author: the header of the addenda lists what each later version added or changed, and it names no change of these sections. No report shows it by a comparison of the two texts." Table, Section 1: "1.1 identical. 1.2: 1 place (the explicit $\tau_N$, my wording)." Section 1.2 is not "the same": it has one insertion (88 words by `vc_diff_summary.log`). Patch G2.
2. **aI-level7.tex:18** (Appendix I, head). Paper: "Version 2 makes the two changes of wording that the report asked for." Table, Section 1: "2 (Lemma R2$_7$): 9 places: the proof "by computation at four reference configurations" with the transport argument is written out (version 1: "checked for … random configurations"). 5: 2 (two pointers to the addenda and to $\max H_4$). 6: 6 (status)"; Section 2, place 5: "the proof for all configurations was written out in version 2". A proof was rewritten, which is more than two changes of wording. (The paper's other sentence, "no statement and no number is changed", is a quotation of `theorem-P-C1-check.md`, Section 3, and stays.) Patch I1.
3. **aE-twotop.tex:401** (Proposition T). Paper: "addenda-v5-check.md, Section 1, confirms by a comparison of the texts that version 5 changes no proof step of Section 4.7". Table, Section 2, place 1: "the words "and $\kappa_\gamma$, $\kappa'_\gamma$ have different types" were inserted in version 5, after `structure-theorem-check` (versions 3, 4). ... the insertion narrows the rule to what its proof shows." The paper's sentence is true (the report says "none in a proof step") and was silent on a changed rule of the statement. Patch E4.
4. **aE-twotop.tex:517** ([GAP 3]). Paper: "Verifier 2 compared version 1 of the source with version 2 (Sections 0, 1, 3 and 4 identical)". Table: "5: 2 (two pointers to the addenda and to $\max H_4$)". The paper named the identical sections and not Section 5, from which Propositions R3$'$ and R4$'$ are taken. Patch E5.
5. **aG-trees.tex:200** against the table. Paper: "Section 6a read the text of version 8 of the addenda (sha256 299e3fc1…16e9 by that report)". Table, Section 1: "`theorem-D-check` (Section 6a) | 8 (no hash in the report)". The report has the hash (`verification2/theorem-D-check.md`, line 127: "## 6a. Corollary S7 of the addenda (text version 8, Section 4.12; sha256 299e3fc1...16e9): **verified**"). Here the table is wrong and the paper is right; the paper's sentence is kept. (Verifier 2 does not hold version 8 in either case, so the result "not comparable" stands.)
6. **checks/aJ-tpl-0.tex:16** (Section J.1). Paper: "The values agree, with these exceptions" followed by six pairs. One more exception exists: `verification2/theorem-F-v3-diff.md` (line 37) states 0307e2ce… for `structure/theorem-R-nodes.zip`, which Table J.C9 lists with fffeaf23… (table of versions, Section 3; the paper's own [GAP 3] of Appendix F2). Patch J1.
7. **checks/aJ-tpl-4.tex:10**. Paper: "Verifier 2 did not unpack version 3 of that archive." Table, Section 3: "two unpacked copies (944 and 961 files): `nodes/`, `children.txt` and all tree files identical to the present members". Not a contradiction for the runs; for the table the present archive was read. Patch J3.
8. **aE-twotop.tex:145** ([GAP 1]). Paper: "The complete table of versions of that agent was not finished when this draft was closed." Out of date. Patch E1.
9. **aF1-pairs-QD.tex:551** ([GAP 1]). Paper (statement of the structure agent): "version 3 is version 2 with three passages changed: the version line; in Section 4 the sentence on the second enumeration of the mode DD, with one added item; and item (a) of Section 7." Table: "4 (the author's checks of the enumeration): 11 places (the second enumeration completed for all $g$; tests on real orbits). 7 (open questions): 4." The same sections; the table counts runs of words (11 and 4), the structure agent counts passages (one in each section). No contradiction; the paper keeps both. The table adds a fact that the paper did not have: between Verifier 2's first copy of the archive and the present archive the three index files differ. Patch F1c.
10. **Table, Section 3, row of the two kits `hsearch8-kit-v2.zip`, `hsearch6-kit.zip`** ("`d5-engine-base-check` (2ebc59e0, ebdaf220) ... whether they are the copies of the day of the report I cannot show"). In the report these two values are sha256 values of source files, not of archives (`d5-engine-base-check.md`, line 6: `hsearch8.cpp` revision 2 d475ba4d…b21a from `hsearch8-kit-v2.zip`; `hsearch6.cpp` revision 2 2ebc59e0…1d1d from `hsearch6-kit.zip`; `hsearch2.cpp` ebdaf220…1dd0 from `d5-engine-code-logs.zip`). Computed for this patch with `sha256sum` on the members of the present archives: `hsearch8.cpp` in `hsearch8-kit-v2.zip` is d475ba4d6014996329df34831566f9e750a01566b46eaa278dc43a1e1702b21a, `hsearch6.cpp` in `hsearch6-kit.zip` is 2ebc59e0df08372bd5365ee786f0a05a97e7e3cf22cc2b9760a355faccb21d1d, `hsearch2.cpp` in `d5-engine-code-logs.zip` is ebdaf2200cb985a33f3112db9fbdd17a48c53a53f50140e9274cd91220051dd0. So the three sources that the report read are members of the present archives. The paper has no sentence on this; the new paragraph of Section 9 repeats the table's weaker statement. This and item 5 are worth passing on to Verifier 2.
11. **aB-inputs.tex:550, s7-claims.tex:21**. Paper: "The document has grown since. The literature agent states that it knows of "no check of the later additions"." Table: the comparison of version 4 with the present text finds in Section 5.3 "a new paragraph "Frames within a level", which states the rule that my report names as its point 3 and found valid". Not a contradiction (the table cannot say which places were already in version 5). The paper's sentences stay; patch B2 adds the table's numbers.

## 4. List (b): version gaps of the paper that the table does not cover; they stay as they are

1. **Reports of other agents that name the document read by a date and not by a hash.** `structure/verification-solvers.md`: "Checked: `solvers/README.md` and `solvers/d5-node-spec.md` (rough first versions of 2026-11-12)"; its Section 4: "Checked: Sections 2 and 3 of the file as published on 2026-11-12" (`literature/d4-lists.md`). `structure/verification-reductions.md`, Part 2: "Version checked: the file as published on 2026-11-12" (`reductions/d6-feasibility.md`). `literature/verification-structure.md`: "`structure/construction.md` and `structure/notes-limits-and-solvers.md` as published at 23:40 on 2026-11-11". Places of the paper that cite these reports: aA-descent.tex:162, 256, 381; aB-inputs.tex:89, 407, 426; aC-search.tex:173, 262, 581, 640. The provenance paragraphs there have no sentence on a version and are not changed; the new paragraph of Section 9 names the four cases. The case of `solvers/README.md` is taken over from `s9-91-new.tex` (its "Third") and checked against the report (quotation above; the head line of the README; 127,401 bytes). The other two cases of `s9-91-new.tex` concern reports of Verifier 2 and are covered by the table (`d4-lists.md`: patch B1; addenda Section 4.9: patches C1, C2).
2. **Versions of the search program** (aC-search.tex, Table of the rules and [GAP 1]; s7-claims.tex:38; s9-status.tex:26, 43): which version each agent read, and the statements that blocks of code are identical in later versions (a comparison of the structure agent; hashes of the author of the program). The table does not speak of programs.
3. **aF1-pairs-QD.tex:551**: the statement of the structure agent on what version 3 of `universal-nodes-D.md` changed and its script `reconstruct_Dv2.py` (`structure/paper-kinds.md`, Part C5). Kept; the table now confirms the identical sections by a comparison of a second agent.
4. **Archives.** `reductions/corollary-S9.zip` (aJ-tpl-0.tex:16: the value in `corollary-S9-check.md` is that of an earlier state): not named in the table. `structure/theorem-R-nodes.zip` ([GAP 3] of Appendix F2): named without a comparison of members. The two kits of the second engine: see list (a), item 10.
5. **Reports of Verifier 2 that the paper cites and that are not rows of the table** (`rows.json` has the 26 reports of the outline; the table names four more): `theorem-R-check.md` (cited in aF2-pairs-EF.tex:581 for the erratum of `theorem-F-check.md` only), `overview-g13-precisions.md`, `checker-W-range-scan.md`. None of them is cited for the verification of a text whose version matters here. The table's Section 5 says that its reports on kind R are not in it.
6. **Programs of other agents inside changed archives** (table, Section 5): for example `pbb.cpp` differs in one copy of `d6-code-logs.zip`, `theoremR_check_d.py` with two logs differs in `level7-w2.zip`, and scripts differ in `kindD-closures.zip`. The paper's sentences on these programs (who ran what) are unchanged.

## 5. List (c): what stays open after the table (for the final report)

1. **Section 4.12 of the addenda (Corollary S7, statement (T178), rule (L)) in version 10 "has not been read by me as a text"** (read in version 8 only, which Verifier 2 does not hold). Cover named by the table: statement (T178) and the lemma on two restrictions with a kind (label `lem:H:4725`) verified in the stage-2 check; Theorem D with rule (L) in Appendix F1, stage 3. No stage-3 report was in the folder when this was written (checked: `verification2/` has `paper-stage1-check.md` and `paper-stage2-check.md` only). Stated in aH (H2), aF1 (F1f, F1e), aG (G3a) and Section 9.
2. **Not comparable, with a cover:** addenda version 7 (Corollary S6 as a text; the paper does not use it as a text); addenda version 9 (Section 4.13; the report read the differences to version 10); `d5-engine.md` version 5 (second engine behind Claims C2 and C4; version 4 against present given for information: Sections 4.1, 5.1, 5.2, 5.3 differ, 5.5 is not in version 4); four documents of the overview audit of 11 November (`d6-light.md` version 5, `verification-solvers.md` of 36,696 bytes, `d5-engine.md` of 33,351 bytes, `solvers/README.md` of 49,638 bytes, the last one held: L1, L2, L5 identical); the first versions of `designs/kindD-tree-rules.md` ([GAP 4] of F1) and `designs/theoremE-trees.md`.
3. **[GAP 1] of Appendix F1, narrowed:** Section 4 of `universal-nodes-D.md` (11 places) and Section 7 (4 places) differ from the version read; the changed text of Section 4 (the second enumeration) is a statement of the structure agent only.
4. **[GAP 3] of Appendix F2:** `structure/theorem-R-nodes.zip` changed; no comparison of members.
5. **Programs of other agents inside changed archives** were not compared line by line.
6. **Reports of other agents** with a date and no hash (list (b), item 1); `reductions/corollary-S9.zip`.
7. **Two points where the table itself needs a correction by its author** (list (a), items 5 and 10): the hash of version 8 is in the report; the two values in the row of the kits are hashes of source files, and these files are in the present archives.
8. **To do by the author of the paper after merging:** the number of files and bytes of the manifest in s10-repro.tex ("701 files (210{,}403{,}208 bytes)") must be read again from `checks/gen_aJ.py`. In the test copy the manifest has 706 lines and 210,687,417 bytes: three lines come from reports that now exist in the folder (`designs/treecheck2p-W-range.md`, `reductions/integer-ranges.md`, `verification2/checker-W-range-scan.md`; the base alone, regenerated, gives 704), and two from patch J1 (`verification2/version-coverage.md`, `verification2/theorem-F-v3-diff.md`). The row for `verification2/version-coverage.md` in `checks/paper_sources.txt` is added by `patch-P5-other.py` (last lines). Appendices B and C print no sha256 of the table in a file table; add a row to the file tables of aB and aC if wanted.

## 6. List (d): every [GAP n] mark and its new state

| mark | subject | state after the table |
|---|---|---|
| Appendix B [GAP 1] (aB:419) | the overview is out of date on the code check of d4list.cpp | unchanged (not a version gap of a report) |
| Appendix B [GAP 2] (aB:182) | no log file of the second computation of max H_4 | unchanged |
| Appendix B [GAP 3] (aB:603) | two documents still say that no second engine ran in list mode | unchanged |
| Appendix B [GAP 4] (aB:545) | history of the row of the status board | unchanged |
| Appendix C [GAP 1] (aC:679, 701, 708, 762, 780) | step (D4); read in version 4 of the program, runs with 7 and 7.3 | unchanged; the table does not cover versions of programs |
| Appendix C [GAP 2] (aC:634) | arguments about the source code and a library | unchanged |
| Appendix C [GAP 3] (aC:472) | three facts stated in the sources without a proof | unchanged |
| Appendix C [GAP 4] (aC:691, 708, 780, 785) | the condition "two copies on disjoint machines" | unchanged |
| Appendix E [GAP 1] (aE:145; cited in aE:567, aI:332, 397, 436) | reports on versions 1 to 5 of the addenda, present version 10 | **closed** (E1): every section compared; places listed |
| Appendix E [GAP 2] (aE:265; cited in aI:332, 436) | data files of an earlier d6-code-logs.zip | **closed for the data files** (E2); programs of other agents in the archive not compared |
| Appendix E [GAP 3] (aE:517; cited in aE:567) | level7-w2.md version 1 and its archive | **closed** (E5) |
| Appendix F1 [GAP 1] (aF1:462, 516, 551) | universal-nodes-D.md versions 1, 2 read; present version 3 | **narrowed** (F1a, F1b, F1c): Sections 1, 2, 3, 5, 6, 8, 9 identical; open: the changed text of Section 4 is a statement of its author |
| Appendix F1 [GAP 2] (aF1:481; s9:115) | a fact on mixture labels, closed there by a proof | unchanged (not a version mark) |
| Appendix F1 [GAP 3] (aF1:591) | the sources state rule (L) in words that differ | unchanged (not a version mark) |
| Appendix F1 [GAP 4] (aF1:587, 595) | rule (L) checked in an earlier version of the designs agent's note | **open** (F1d, F1e): not comparable; covered by the report's own proof of rule (L) |
| Appendix F1 [GAP 5] (aF1:140, 408) | definitions that differ in words | unchanged (not a version mark) |
| Appendix F2 [GAP 1] (aF2:417) | theorem-E-logs.zip is not the file whose sha256 the report lists | **closed** (F2a): 19 of 20 members identical, checksum file changed, 2 members added |
| Appendix F2 [GAP 2] (aF2:417) | a sentence of the source against the count of the report | unchanged (not a version mark) |
| Appendix F2 [GAP 3] (aF2:581) | theorem-R-nodes.zip is not the file whose sha256 the note lists | **open** (F2b): the table names the archive without a comparison of members |
| Appendix G [GAP 1] (aG:141) | d6-light.md: head line "Version 7", change note version 8 | **closed** (G1): present file is the text read as version 8; Sections 4a.1 to 4a.6 identical from version 6; version 7 to present: 2 places, the change note |
| Appendix G [GAP 2] (aG:141, 163) | later reports cite d6-light-check.md, which read version 4 without Section 4a | unchanged/open (a citation, not a comparison of versions) |
| Appendix G [GAP 3] (aG:366) | status lines of the record note older than the verification | unchanged |
| Appendix G [GAP 4] (aG:377) | the letter (S) denotes two rules in the sources | unchanged |
| Appendix G [GAP 5] (aG:468) | no report lists the monotonicity statement as verified | unchanged |
| Appendix G [GAP 6] (aG:464) | no written definition of an accepted tree in the sources | unchanged |
| new, without a number | Section 4.12 of the addenda in version 10 not read as a text | **open**; stated at H2, F1f, F1e, G3a and in Section 9 |
