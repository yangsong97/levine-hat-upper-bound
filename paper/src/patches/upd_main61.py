import re,sys,os
P='/home/factory-user/work/hats/paper/'
def rep(f,old,new,cnt=1):
    s=open(P+f).read()
    assert s.count(old)==cnt,(f,old[:70],s.count(old))
    s=s.replace(old,new)
    open(P+f,'w').write(s)
VC3=r'''version 3, sha256 \sha{d4ea89d6\ldots 6518}'''
# --- Appendix A (released): two provenance paragraphs
rep('aA-descent.tex',
r'''\file{verification2/version-coverage.md}, version 1, sha256 \sha{6d96e0841eec3fc467429983084ef50e25c04c1b764ef04308b0e02d1c6cd96c}, Section 1, finds Lemma S0''',
r'''\file{verification2/version-coverage.md}, version 3, sha256 \sha{d4ea89d61c88ab4593f4ad5074c79910935f23cb47526f5947ca9e3ed3426518}, Section 1, finds Lemma S0''')
rep('aA-descent.tex',
r'''Verifier 2 does not hold version 9, and its table of versions names that Section 8a as what covers this (\file{verification2/version-coverage.md}, Sections 1 and 4).''',
r'''Verifier 2 does not hold the file of version 9. By version 3 of its table of versions the whole Section 4.13 of version 9 is recorded as it read it (62 lines); 60 of these lines are identical in the present text, and the differences are the status words of the head line and the four additions of version 10 that Section 8a of the report names (\file{verification2/version-coverage.md}, version 3, Sections 1 and 4). Limits, by the table: only the lines that were read are recorded, and the hash of the file of version 9 cannot be computed again.''')
# --- Appendix B
rep('aB-inputs.tex',
r'''(\file{verification2/version-coverage.md}, version 1, sha256 \sha{6d96e084\ldots d96c}, Section 1), Sections 2.1 to 2.4 are identical''',
r'''(\file{verification2/version-coverage.md}, '''+VC3+r''', Section 1), Sections 2.1 to 2.4 are identical''')
rep('aB-inputs.tex',
r'''Verifier 2 does not hold version 5, and its table of versions lists it as not comparable (\file{verification2/version-coverage.md}, Sections 1 and 4). For information it compared version 4, which its earlier report on the same engine read, with the present text: the four sections of that earlier report (4.4, 4.5, 4.6 and 5.4) are identical; of the sections of the later report, Sections 2, 3, 4.2 and 4.3 are identical, Section 4.1 differs in 3 places, Section 5.1 in 2, Section 5.2 in 7 and Section 5.3 in 3, and Section 5.5 is not in version 4; which of these places were already in version 5 it cannot say.''',
r'''Verifier 2 does not hold the file of version 5. By version 3 of its table of versions (\file{verification2/version-coverage.md}, '''+VC3+r''', Sections 1 and 4) every section that the report verified is recorded as it was read, in three readings of the lines 92 to 186, 271 to 316 and 316 to 426 of version 5, and was compared with the present text: Sections 2, 3, 4.2, 4.3 and 5.4 are identical; Section 4.1 differs in 3 places (37 words), Section 5.1 in 2, Section 5.2 in 7 (116 words) and Section 5.3 in 3 (27 words), and every one of these changes is the answer of the author to one of the three remarks of that report; Section 5.5 has one new paragraph of 190 words, ``Under which roots an orbit is written'', which Verifier 2 read for that version of its table (in its words statements about programs, on which no step of a proof rests, and which it did not compare with the code). The four sections of its earlier report on the same engine (4.4, 4.5, 4.6 and 5.4) are identical in version 4, which it holds, and in the present text. Not recorded are the lines 427 to 564 of version 5 (Sections 6 and 7, which the report did not verify). The table is a statement of the agent that wrote the reports; the orchestrator did not repeat this row.''')
rep('aB-inputs.tex',
r'''Verifier 2 read it in version 5, which it does not hold, so that it cannot compare what it read with the present text (\file{verification2/version-coverage.md}, Sections 1 and 4; see the paragraph ``For (C)'' of Section~\ref{sec:B:H5}).''',
r'''Verifier 2 read it in version 5, of which it does not hold the file; by version 3 of its table of versions the section is recorded as it read it, and against that text the present section has one new paragraph of 190 words, ``Under which roots an orbit is written'', which Verifier 2 read on 19 November 2026 for the table: statements about programs, not compared with the code (\file{verification2/version-coverage.md}, version 3, Sections 1 and 4; see the paragraph ``For (C)'' of Section~\ref{sec:B:H5}).''')
# --- Section 7, Claim C2
rep('s7-claims.tex',
r'''(the document has grown since, and the additions are unchecked; Verifier 2 does not hold the version that it read, and its table of versions lists it as not comparable: Appendix~\ref{app:B})''',
r'''(the document has grown since; Verifier 2 does not hold the file of the version that it read, but the sections that its report verified are recorded as it read them, and by its table of versions they are identical in the present text or changed only in answer to the remarks of that report, with one new paragraph that it read on 19 November 2026: Appendix~\ref{app:B})''')
# --- Appendix C, E, I
rep('aC-search.tex',
r'''(\file{verification2/version-coverage.md}, version 1, Section 1 and Section 2, place 4)''',
r'''(\file{verification2/version-coverage.md}, version 3, Section 1 and Section 2, place 4)''')
rep('aE-twotop.tex',
r'''(\file{verification2/version-coverage.md}, version 1, sha256 \sha{6d96e084\ldots d96c}, Sections 1 and 2;''',
r'''(\file{verification2/version-coverage.md}, '''+VC3+r''', Sections 1 and 2;''')
rep('aI-level7.tex',
r'''(\file{verification2/version-coverage.md}, version 1, sha256 \sha{6d96e084\ldots d96c}, Sections 1 to 3)''',
r'''(\file{verification2/version-coverage.md}, '''+VC3+r''', Sections 1 to 3)''')
# --- Section 9
rep('s9-status.tex',
r'''and Section 9 of its \file{solvers/integer-ranges.md} (\sha{c8f0231c\ldots f8c3}).''',
r'''and Section 9 of its \file{solvers/integer-ranges.md} (version 2, \sha{611055d3\ldots 01b1}).''')
rep('s9-status.tex',
r'''\item For both values: the audit of the project's overview by Verifier 2 says of these two inputs that it did not examine them, except that the cited reports exist.''',
r'''\item For both values: the audit of the project's overview by Verifier 2 says of these two inputs that it did not examine them (its Section 6, and a cell of the table of its Section 2: ``not examined, except that the cited reports exist''; the second half of these words is a statement about other documents, of the kind that the audit calls ``read'', and nothing in this paper rests on it).''')
# --- Section 10
rep('s10-repro.tex',
r'''were made by Verifier 2 on its own copies, and the folder holds its table, its programs and its log of the places that differ (\file{verification2/version-coverage.md}, \file{verification2/version-coverage.zip}).''',
r'''were made by Verifier 2 on its own copies, and the folder holds its table, its programs and its log of the places that differ (\file{verification2/version-coverage.md}, \file{verification2/version-coverage.zip}). For four versions that it does not hold, the texts that it read are taken from the transcript of its session, which the project keeps; the programs and logs of these comparisons are in \file{verification2/version-coverage-v2-add.zip} and \file{verification2/version-coverage-v3-add.zip}.''')
# --- Appendix J, template 5: time of list run 2
rep('checks/aJ-tpl-5.tex',
r'''list run 2: not stated. Second engine: 143.3 processor-hours.''',
r'''list run 2: not stated by the documents; 0.47 machine-hours by its 16 companion files (Section~\ref{sec:J:C4}), not in the sums of this table. Second engine: 143.3 processor-hours.''')
# --- notes
rep('aJ-notes.md',
'- **C1.** The solvers agent\'s run of `d4search` for $\\max H_4$: command line, log, machine, time (the folder has its statement in `solvers/README.md`, Section 3, and the program).',
'- **C1.** The solvers agent\'s runs of `d4search` for $\\max H_4$ of 11 November: command line, log, machine, time (the folder has its statement in `solvers/README.md`, Section 3, and the program; since 19 November it also has the logs of a rerun by the author, `solvers/c1-d4search-rerun.zip`, which is not the run of record).')
rep('aJ-notes.md',
'- **C4.** The time of list run 2 on the orchestrator\'s machine (the run itself is not in the folder).',
'- **C4.** The time of list run 2 on the orchestrator\'s machine is stated in no document (stage 4: the run is in the folder since 18 November, and its 16 meta files give 1,675 s, 0.47 machine-hours, which is not in the sums).')
rep('aJ-notes.md',
'list run 2 not stated; second engine 143.3 processor-hours',
'list run 2 not stated by the documents (0.47 by its meta files, not in the sum); second engine 143.3 processor-hours')
s=open(P+'aG-notes.md').read()
old='`overview-audit.md` Section 9 and `overview-v17-reading.md` name it'
assert s.count(old)==1
open(P+'aG-notes.md','w').write(s.replace(old,'`overview-audit.md`, last line of its Section 8, and `overview-v17-reading.md` name it'))
rep('aB-notes.md','one table of 56 files and archive members with sizes and sha256.','one table of files and archive members with sizes and sha256 (56 rows when these notes were written; 60 rows at stage 4).')
print('ok')
