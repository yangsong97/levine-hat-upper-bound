#!/usr/bin/env python3
# patch-P5-other.py : version gaps (paper patch P5). Replaces the paper's sentences on version gaps between a verifying report
# and the present source or archive by what the table of versions of Verifier 2 establishes
# (verification2/version-coverage.md, version 1, sha256 6d96e0841eec3fc467429983084ef50e25c04c1b764ef04308b0e02d1c6cd96c).
# Files: aB-inputs.tex, aC-search.tex, aG-trees.tex, s7-claims.tex, checks/aJ-tpl-0.tex, -3.tex, -4.tex (other helpers change these files: every old string is one sentence or less; the plain forms are in patch-P5-changes.md).
# Use: python3 patch-P5-other.py <copy of /tmp/paper-base2>
import sys; P=sys.argv[1].rstrip('/')+'/'
def rep(f,old,new,count=1):
    t=open(P+f).read(); n=t.count(old); assert n==count,(f,old[:70],n); open(P+f,'w').write(t.replace(old,new))

# ---------------- aB-inputs.tex
# B1 (line 407 of the base): addition (no sentence on this gap before)
rep('aB-inputs.tex', r"""It read \file{d4canon2.cpp}.""", r"""It read \file{d4canon2.cpp}. The text of \file{literature/d4-lists.md} that this report read had 21{,}258 bytes; the file in the folder has 44{,}189. By the table of versions of Verifier 2 (\file{verification2/version-coverage.md}, version 1, sha256 \sha{6d96e084\ldots d96c}, Section 1), Sections 2.1 to 2.4 are identical, word by word; Section 1 differs in 3 places (who checked) and Section 3 in 9 small places (pointers); Section 2.5, the kernel rule with a proof, is new. The report had found that proof missing and gives one in its own Section 2.5; for its table Verifier 2 has now read the lemma of the present Section 2.5 and finds it correct and its proof complete.""")
# B2 (line 550 of the base): replace; stays OPEN (version 5 of the document of the second engine is not comparable)
rep('aB-inputs.tex', r"""The document has grown since.""", r"""The document has grown since: the report read version 5 (54{,}519 bytes), and the folder has version 8 (68{,}301 bytes). Verifier 2 does not hold version 5, and its table of versions lists it as not comparable (\file{verification2/version-coverage.md}, Sections 1 and 4). For information it compared version 4, which its earlier report on the same engine read, with the present text: the four sections of that earlier report (4.4, 4.5, 4.6 and 5.4) are identical; of the sections of the later report, Sections 2, 3, 4.2 and 4.3 are identical, Section 4.1 differs in 3 places, Section 5.1 in 2, Section 5.2 in 7 and Section 5.3 in 3, and Section 5.5 is not in version 4; which of these places were already in version 5 it cannot say.""")
# B3 (line 601 of the base): addition; stays OPEN
rep('aB-inputs.tex', r"""is of a later version and ``has not been second-read''.""", r"""is of a later version and ``has not been second-read''. That section is Section 5.5 of the document; Verifier 2 read it in version 5, which it does not hold, so that it cannot compare what it read with the present text (\file{verification2/version-coverage.md}, Sections 1 and 4; see the paragraph ``For (C)'' of Section~\ref{sec:B:H5}).""")

# ---------------- aC-search.tex
# C1 (line 640 of the base): addition (one of the five places of Section 2 of the table; no sentence on this gap before)
rep('aC-search.tex', r"""and by the literature agent, who raised the same two points.""", r"""and by the literature agent, who raised the same two points. That report read version 5 of the addenda, and the paragraph ``Hypotheses made explicit'' is of version 6: it was added from the points of the report, so that the source of the proposition reads differently now than in the version that was verified. A later report of Verifier 2, which read version 6, says of the condition of point P1 that it is ``in the text as meant'' (\file{verification2/addenda-v6-check.md}, Section 5), and by the table of versions of Verifier 2 Section 4.9 is identical in version 6 and in the present version 10 (\file{verification2/version-coverage.md}, version 1, Section 1 and Section 2, place 4).""")
# C2 (line 459 of the base): addition (pointer)
rep('aC-search.tex', r"""(\file{verification2/addenda-v5-check.md}, Sections 2.1 and 2.2;""", r"""(\file{verification2/addenda-v5-check.md}, Sections 2.1 and 2.2, on version 5 of the addenda, for which see the provenance of Proposition~\ref{prop:TB1};""")

# ---------------- aG-trees.tex
# G1 (line 141 of the base): addition; [GAP 1] of Appendix G: CLOSED
rep('aG-trees.tex', r"""for version 8 see \textbf{[GAP 1]}.""", r"""for version 8 see \textbf{[GAP 1]}. The mark is closed by the table of versions of Verifier 2 (\file{verification2/version-coverage.md}, version 1, \sha{6d96e084}, Section 1): the present file is the text that \file{verification2/shallow-addenda-check.md} read as version 8; between version 6 and the present file Sections 4a.1 to 4a.6 are identical, word by word; and between version 7 and the present file 2 places of the whole document differ, 86 words, which are the change note.""")
# G2 (line 163 of the base): replace (the old sentence is no longer true; and the comparison finds one place in Section 1.2)
rep('aG-trees.tex', r"""No report shows it by a comparison of the two texts.""", r"""Verifier 2 has now compared the two texts word by word (\file{verification2/version-coverage.md}, Section 1): Section 1.1 is identical, and Section 1.2 differs in one place, the explicit $\tau_N$, an insertion in the wording of Verifier 2.""")
# G3a (line 200 of the base): addition: the gap of Section 4.12 of the addenda at the provenance of rule (R) in a tree (OPEN; covered by the report's own proof)
rep('aG-trees.tex', r"""that Section 4.12 is the same in version 10 is this statement of the author.""", r"""that Section 4.12 is the same in version 10 is this statement of the author. Verifier 2 does not hold version 8, and of the present version 10 its table of versions says: ``Section 4.12 of version 10 has not been read by me as a text'' (\file{verification2/version-coverage.md}, Sections 1 and 4). This gap is open. For rule (R) it is covered by the report itself, which proves the rule in its own words (its Section 7b, quoted above); in the words of the table, ``rule (L) and the rules of the trees are verified in the report by my own proofs''.""")
# G3b (line 200 of the base): replace (the author's statement is replaced by the comparison)
rep('aG-trees.tex', r"""by the header of the addenda, version 3 added one sentence to the proof of Theorem R after a remark of the verifier (author's statement).""", r"""by a comparison of Verifier 2, Section 4.2 of the present text differs from version 1 in two insertions, a parenthesis that $P'$ need not be pair-free, with Lemma S0, and a program name (\file{verification2/version-coverage.md}, Section 1).""")
# G4 (line 379 of the base): addition
rep('aG-trees.tex', r"""version 1 (\sha{379f6cdd}), which read version 1 of that file.""", r"""version 1 (\sha{379f6cdd}), which read version 1 of that file; Section 1 is identical in the two versions (\file{verification2/version-coverage.md}, Section 1).""")
# G5 (line 612 of the base): addition (table of the internal documents of the appendix)
rep('aG-trees.tex', r"""\path{verification2/S0-hypothesis-check.md}&2026-11-18&37{,}732&""", r"""\path{verification2/version-coverage.md}&1&17{,}777&\texttt{6d96e0841eec3fc467429983084ef50e\allowbreak 25c04c1b764ef04308b0e02d1c6cd96c}\\
\path{verification2/S0-hypothesis-check.md}&2026-11-18&37{,}732&""")

# ---------------- s7-claims.tex
# S7 (line 21 of the base): addition; stays OPEN
rep('s7-claims.tex', r"""(the document has grown since, and the additions are unchecked)""", r"""(the document has grown since, and the additions are unchecked; Verifier 2 does not hold the version that it read, and its table of versions lists it as not comparable: Appendix~\ref{app:B})""")

# ---------------- checks/aJ-tpl-0.tex
# J1 (line 16 of the base): addition (and one archive that the list of exceptions had left out)
rep('checks/aJ-tpl-0.tex', r"""\path{verification2/corollary-S9-check.md} for \path{reductions/corollary-S9.zip}.""", r"""\path{verification2/corollary-S9-check.md} for \path{reductions/corollary-S9.zip}. One more exception of this kind is \path{verification2/theorem-F-v3-diff.md} for \path{structure/theorem-R-nodes.zip}. For the first five archives of this list Verifier 2 has compared the members of its own copies with the members of the present archives (\path{verification2/version-coverage.md}, Section 3; see the paragraph ``Reports that read an earlier version'' of Section~\ref{sec:status}): the data members that its computations read (node lists, children lists, trees) are identical, and the differences are README files, manifests, logs, tables and scripts. For \path{structure/theorem-R-nodes.zip} that table gives no comparison of the members, and it does not name \path{reductions/corollary-S9.zip}.""")

# ---------------- checks/aJ-tpl-3.tex
# J2 (line 240 of the base): addition
rep('checks/aJ-tpl-3.tex', r"""the folder holds later states of both (Section~\ref{sec:J:conv}).""", r"""the folder holds later states of both (Section~\ref{sec:J:conv}). By the table of versions of Verifier 2 that is named there, the three node files of the first archive that its programs read are identical in its copies and in the present archive; of its copy of the second archive 14 of 20 files are identical to the present members, among them the node files and the manifest; and its run of 18 November on the 131 trees used the present archive.""")

# ---------------- checks/aJ-tpl-4.tex
# J3 (line 10 of the base): addition
rep('checks/aJ-tpl-4.tex', r"""Verifier 2 did not unpack version 3 of that archive.""", r"""Verifier 2 did not unpack version 3 of that archive for these runs. For its table of versions it compared its two unpacked copies of earlier states (944 and 961 files) with the present archive: the directory \texttt{nodes/}, the file \texttt{children.txt} and all tree files are identical to the present members, and the files that differ are the README file, checksums, manifests, tables, to-do lists, one log and scripts (Section~\ref{sec:J:conv}).""")
# J4 (line 168 of the base): addition
rep('checks/aJ-tpl-4.tex', r"""(every number of Sections 0, 4 and 5 of version 1 of \path{reductions/corollary-S9.md}, in exact fractions)""", r"""(every number of Sections 0, 4 and 5 of version 1 of \path{reductions/corollary-S9.md}, in exact fractions; in version 2, the present one, Section 4 is identical, and Sections 0 and 5 differ in decimals, in a sign $=$ replaced by $<$ and in an inserted remark, by the table of versions named in Section~\ref{sec:J:conv})""")

# ---------------- checks/paper_sources.txt : one row for the table of Section J.2 (gen_aJ_docs.py fills in size and sha256)
ps=P+'checks/paper_sources.txt'; t=open(ps).read()
if 'verification2/version-coverage.md' not in t: open(ps,'w').write(t.rstrip('\n')+'\n'+'0'*64+' 0 verification2/version-coverage.md\n')
