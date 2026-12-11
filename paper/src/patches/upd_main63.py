import re, sys, io
P = '/home/factory-user/work/hats/paper/'
def rep(f, old, new, cnt=1):
    s = open(P+f).read()
    c = s.count(old)
    assert c == cnt, (f, c, old[:90])
    s = s.replace(old, new)
    open(P+f, 'w').write(s)
    print('ok', f, cnt, old[:60].replace('\n',' '))

NOTE = r"\file{verification2/overview-audit-note.md}"
# ---------------- aB-inputs.tex
rep('aB-inputs.tex',
r"""\item Verifier 2's audit of the chain did not examine this input or Computation~\ref{comp:H5}: the table of its Section 2 says ``not examined, except that the cited reports exist'', and its Section 6 lists both among the things that it did not check. Its verdicts on the theorems that use them are given the two values. This paper takes no verification of the two inputs from that audit; the reports on them are cited in this appendix directly.""",
r"""\item Verifier 2's audit of the chain (\file{verification2/overview-audit.md}) did not examine this input or Computation~\ref{comp:H5}: its Section 6 lists both among the things that it did not check, and the row ``Sec. 3 table'' of the table of its Section 2 says ``not examined''. That row goes on with the words ``except that the cited reports exist''. They say nothing about $\max H_4$: the overview of 12 November 2026 named ``two codes'' and no report for it. For $\max H_5\le\frac{17}{48}$ they mean one report, the audit of Section~\ref{sec:B:H5}, of which Verifier 2 had the headings and the name of the file on that day and which it did not read (its note on the audit, version 3 of 19 November 2026, Section 12, point 1; the two rows of the overview of that day were looked up by us in a copy of that version). Its verdicts on the theorems that use the two inputs are given the two values. This paper takes no verification of the two inputs from that audit; the reports on them are cited in this appendix directly.""")

rep('aB-inputs.tex',
r"""Section 2 (the table, row ``Sec. 3 table'', with the words quoted above) and Section 6 (what it did not check).""",
r"""Section 2 (the table, row ``Sec. 3 table'', with the words quoted above) and Section 6 (what it did not check); on the second half of that row, the note of Verifier 2 on its audit, \file{verification2/overview-audit-note.md} (version 3 of 19 November 2026, 01:39 UTC; sha256 \sha{7e80d2a0\ldots e684}), Section 7 (cell 24) and Section 12 (point 1).""")

rep('aB-inputs.tex',
r"""By the note of Verifier 2 of 19 November 2026 (\file{verification2/overview-audit-note.md}, sha256 \sha{70134a9b\ldots fa21}, items 4 and 5) this part of the audit was not matched against Verifier 2's own readings, and Verifier 2 will read it against the sources when it checks this appendix. This section cites the audit for no fact.""",
r"""By the note of Verifier 2 on its audit (\file{verification2/overview-audit-note.md}, version 3 of 19 November 2026, sha256 \sha{7e80d2a0\ldots e684}) two sub-agent tasks collected quotations for the audit, and Verifier 2 has since read these parts against their sources itself: the sentence on the claim of the builder holds (Section 10 of the note, first row); the cells on where the arguments of the two builders are written and on what no second agent has checked hold with two differences, namely that the proof of the first builder was reworded after 12 November 2026 and that the sentence on the code of \file{d4list.cpp} is out of date since Verifier 2 read that program (Section 7, cells 10 and 11, and Section 12, point 3); the items (c) and (e) of finding F3 were not yet read against their sources (Section 11). This section cites the audit for no fact.""")

rep('aB-inputs.tex',
r"""By the note of Verifier 2 of 19 November 2026 (\file{verification2/overview-audit-note.md}, items 4 and 5) it was not matched against Verifier 2's own readings, and Verifier 2 will read it against the sources when it checks this appendix.""",
r"""Two sub-agent tasks had collected quotations for the audit; Verifier 2 has since read this sentence against the sources itself and counted the root lines again (its note on the audit, \file{verification2/overview-audit-note.md}, version 3 of 19 November 2026, Section 10: the hash, the options and the 291 root lines with \texttt{F1=ok} hold; no run was repeated).""")

rep('aB-inputs.tex',
r"""Verifier 2 did not examine this input in its audit of the chain; its verdict""",
r"""Verifier 2 did not examine this input in its audit of the chain (\file{verification2/overview-audit.md}, Section 6); its verdict""")

rep('aB-inputs.tex',
r"""and Verifier 2's audit of it (Section 9, item 3).""",
r"""and Verifier 2's audit of it (\file{verification2/overview-audit.md}, Section 9, item 3).""")

rep('aB-inputs.tex',
r"""(0 mismatches; largest $K_5=M$ in every run, the threshold run at $M$ included). It tried to refute""",
r"""(0 mismatches; largest $K_5=M$ in every run, the threshold run at $M$ included). For run (1) the count of that comparison stood in no report of Verifier 2 until 19 November 2026. On that day it ran the comparison again on the published archive of the run, with its programs of 12 November: $119{,}610$ leaf lines in 16 files, $97{,}244$ different strings, 0 mismatches of $H_5$, of $\omega_5$ and of the number of blocks, no leaf at or below the floor, none with a pair, largest value $M$ on $2{,}740$ different leaves (the lines of its log \file{c4_rerun.log}; read by us in the log). It tried to refute""")

rep('aB-inputs.tex',
r"""(4) and the tests of the list: \file{verification2/list-tests.md} (version 3, sha256 \sha{20bffc53\ldots d582}), list 3.""",
r"""(4) and the tests of the list: \file{verification2/list-tests.md} (version 3, sha256 \sha{20bffc53\ldots d582}), list 3: line 43 of the file for the equivalence of the $95{,}541$ leaves with the 962 lines, and the remark of its line 56 for the comparison of the values leaf by leaf; for the count of that comparison in run (1), Section 12 of \file{verification2/overview-audit-note.md} (version 3, sha256 \sha{7e80d2a0\ldots e684}) with the log \file{c4_rerun.log} in \file{verification2/overview-audit-note-v3-add.zip} (sha256 \sha{b2c2e297\ldots ed58}).""")

rep('aB-inputs.tex',
r"""\path{verification2/overview-audit-note.md} (19 November 2026) & 7{,}552 & \texttt{70134a9b609e4f60a52cd771b7e43520b57c235246a3f91da85a7d9f0ed9fa21}\\""",
r"""\path{verification2/overview-audit-note.md} (version 3, 19 November 2026) & 51{,}323 & \texttt{7e80d2a0724dad9efc4b3701edd0f2c348f4e8178ef1f93e4ac00300faabe684}\\
\path{verification2/overview-audit-note-v3-add.zip} & 17{,}318 & \texttt{b2c2e297b84f5aa63583b5ab2a16642703bcb1a5b8999c673040f4f3afb2ed58}\\""")

# ---------------- s9-status.tex
rep('s9-status.tex',
r"""that collected literal quotations of the cited places, and the cells of that audit of the kind ``I read the cited text'' were not matched against Verifier 2's own readings (its note \file{verification2/overview-audit-note.md} of 19 November 2026). The derivations and computations that the audit prints do not depend on these tasks.""",
r"""that collected literal quotations of the cited places (its note \file{verification2/overview-audit-note.md}, version 3 of 19 November 2026, 01:39 UTC, sha256 \sha{7e80d2a0\ldots e684}; a statement of that agent about its own report, from the records of its session). For version 2 of the note Verifier 2 opened the place that each cell of the audit of the kind ``I read the cited text'' cites, in the present texts: of 30 cells, 20 hold, 10 hold with a difference (the cited text was extended or reworded after 12 November, or a sentence that no second-agent report exists has been overtaken by later reports, or, in one cell, the audit is loosely worded) and none fails. By its records of 12 November one description of a cited place rested on a quotation in a task report alone, and two cells rested on a search hit of its own for the verdict sentence, without a reading of the section. The derivations and computations that the audit prints do not depend on these tasks.""")

rep('s9-status.tex',
r"""the finding of the audit that is named beside the derivation also has two sentences of the kind ``read''; the paper states these two facts with their source.""",
r"""the finding of the audit that is named beside the derivation also has two sentences of the kind ``read''; the paper states these two facts with their source. Verifier 2 checked four of these points itself and agrees with them (Section 12 of version 3 of its note): the half sentence of item (v), the two sentences beside Theorem~\ref{thm:hint}, a wrong label in a note file of Appendix~\ref{app:B}, and the wrong citation in Appendix~\ref{app:J}. For the last it ran its comparison of the leaves of the first list run again on 19 November 2026, because the count had stood in no report of it (Section~\ref{sec:J:C4}).""")

rep('s9-status.tex',
r"""\item For both values: the audit of the project's overview by Verifier 2 says of these two inputs that it did not examine them (its Section 6, and a cell of the table of its Section 2: ``not examined, except that the cited reports exist''; the second half of these words is a statement about other documents, of the kind that the audit calls ``read'', and nothing in this paper rests on it). The verdicts""",
r"""\item For both values: the audit of the project's overview by Verifier 2 (\file{verification2/overview-audit.md}) did not examine these two inputs (its Section 6, and the row ``Sec. 3 table'' of the table of its Section 2: ``not examined''). The words that follow in that row, ``except that the cited reports exist'', are not a statement about either check: by the note of Verifier 2 on its audit (version 3, Section 12, point 1) the overview of that day cited no report for $\max H_4$, and for $\max H_5\le\frac{17}{48}$ it cited one report, which Verifier 2 did not read. The verdicts""")

# ---------------- s7-claims.tex
rep('s7-claims.tex',
r"""every leaf of the first run was re-evaluated by Verifier 2 with its own program (no mismatch);""",
r"""every leaf of the first run was re-evaluated by Verifier 2 with its own program (119{,}610 leaf lines, 0 mismatches, by the log of its repetition of 19 November 2026);""")

# ---------------- aJ-tpl-1.tex
rep('checks/aJ-tpl-1.tex',
r"""Verifier 2 evaluated the leaves of the first list run again with its own programs (\path{verification2/list-tests.md}, version 3, section ``The lists'': the 95{,}541 different leaves of that run are each equivalent to a line of its orbit list, and by the last remark of the section the leaves of the runs ``were also re-evaluated one by one against the engine's values'', with ``0 value mismatches'').""",
r"""Verifier 2 evaluated the leaves of the first list run again with its own programs (\path{verification2/list-tests.md}, version 3, section ``The lists'': by line 43 of the file the 95{,}541 different leaves of that run are each equivalent to a line of its orbit list, and by the last remark of the section, line 56, the leaves of the runs ``were also re-evaluated one by one against the engine's values'', with ``0 value mismatches''). That remark has no count, and until 19 November the count for this run stood in no report of Verifier 2. On that day it ran the comparison again on the published archive, with its programs of 12 November (\path{verification2/overview-audit-note.md}, version 3, Section 12; log \path{c4_rerun.log}, Table~\ref{tab:J:C4}). The log says: ``16 .above files, 119610 leaf lines, 97244 distinct partitions; engine values (S5, m, oscW, oscM) against my exact H\_5, omega\_5, blocks: 0 mismatches; leaves with K\_5 <= f: 0; not pair-free: 0'', and ``log files 16 ; root lines 4185 ; with F1=ok 4185 ; without 0''. No acceptance script of the project reads this log.""")

rep('checks/aJ-tpl-1.tex',
r"""F structure/predictions-list-mode.zip | the structure agent's predicted family
H The second engine""",
r"""F structure/predictions-list-mode.zip | the structure agent's predicted family
M verification2/list-tests-code.zip :: leaves_check.py | Verifier 2's comparison of the leaves of a list run with its own evaluator
F verification2/overview-audit-note-v3-add.zip | programs and logs of version 3 of Verifier 2's note on its audit
M verification2/overview-audit-note-v3-add.zip :: overview-audit-note-v3-add/c4_rerun.log | log of that comparison for list run 1, run again on 19 November
H The second engine""")

# ---------------- notes
rep('aB-notes.md',
'''Verifier 2's audit of the chain: "not examined, except that the cited reports exist".''',
'''Verifier 2's audit of the chain: "not examined" (Section 6, and the row "Sec. 3 table" of the table of Section 2; the words that follow in that row, "except that the cited reports exist", say nothing about this input, for which the overview of 12 November cited no report: `verification2/overview-audit-note.md`, version 3, Section 12, point 1).''')

rep('aB-notes.md',
'''| `verification2/overview-audit-note.md` (19 November 2026) | 7,552 | `70134a9b609e4f60a52cd771b7e43520b57c235246a3f91da85a7d9f0ed9fa21` |''',
'''| `verification2/overview-audit-note.md` (version 3, 19 November 2026, 01:39 UTC) | 51,323 | `7e80d2a0724dad9efc4b3701edd0f2c348f4e8178ef1f93e4ac00300faabe684` |
| `verification2/overview-audit-note-v3-add.zip` | 17,318 | `b2c2e297b84f5aa63583b5ab2a16642703bcb1a5b8999c673040f4f3afb2ed58` |''')

rep('aB-notes.md',
'''Checks of 19 November 2026 for the citations of `verification2/overview-audit.md` (occasion: Verifier 2's note `verification2/overview-audit-note.md`; made by a sub-agent of the author of the paper; no further agent has verified them).''',
'''Checks of 19 November 2026 for the citations of `verification2/overview-audit.md` (occasion: Verifier 2's note `verification2/overview-audit-note.md`, version 1; made by a sub-agent of the author of the paper and read again by the author). State after version 3 of the note (01:39 UTC): Verifier 2 checked the points on the row "Sec. 3 table", on the label of the quotation of row E.1 and finding F3 (b), and on the citation for the leaves of list run 1, and agrees with them (its Section 12, points 1, 3 and 4); it has read Section 3 (c) of the audit against the sources itself (its Section 10, all rows hold) and the cells of row E.1 (its Section 7, cells 10 and 11, which hold with a difference). The appendix cites the note in version 3.''')

rep('aB-notes.md',
'''(a statement of what was not checked; the half sentence "except that the cited reports exist" is of the kind "read", and the paper takes nothing from it).''',
'''(a statement of what was not checked; the half sentence "except that the cited reports exist" is of the kind "read". By version 3 of Verifier 2's note, Section 12, point 1, it says nothing about $\\max H_4$, for which the overview of 12 November named "two codes" and no report, and for $\\max H_5\\le\\frac{17}{48}$ it means `literature/audit-17-48.md`, of which Verifier 2 had the headings and the file name and which it did not read. The two rows were looked up in the author's copy of the overview of that day (18,309 bytes, sha256 752e00071fa50276b6489df32dc64f878a775c4154f59f4f56204a0fb2980876): "two codes" and "audit of the external code; two engines of ours". The paper quotes the first half only and takes nothing from the second).''')

rep('aA-notes.md',
'''| `verification2/overview-audit-note.md` (added on 2026-11-19; cited in R2 and in list (f)) | 7,552 | `70134a9b609e4f60a52cd771b7e43520b57c235246a3f91da85a7d9f0ed9fa21` |''',
'''| `verification2/overview-audit-note.md` (added on 2026-11-19; version 3 of 01:39 UTC; cited in R2 and in list (f)) | 51,323 | `7e80d2a0724dad9efc4b3701edd0f2c348f4e8178ef1f93e4ac00300faabe684` |''')

rep('aA-notes.md',
'''and by Verifier 2's note of 19 November 2026 (`verification2/overview-audit-note.md`, item 4) such cells were not matched against Verifier 2's own readings. This entry does not rest on F1.''',
'''and by version 1 of Verifier 2's note of 19 November 2026 (`verification2/overview-audit-note.md`, item 4) such cells had not been matched against Verifier 2's own readings. In version 3 of the note (Section 12, point 2) Verifier 2 read both sentences of F1 against `hint-framework.md` itself and confirms them, with the same two lines for the word "affine". This entry does not rest on F1.''')

rep('aA-notes.md',
'''Occasion: the note of Verifier 2 on its audit (`verification2/overview-audit-note.md`, 19 November 2026). The five provenance paragraphs of the appendix that cite the audit were compared with the audit by a sub-agent of the author of the paper. No statement and no proof of the appendix was changed.''',
'''Occasion: the note of Verifier 2 on its audit (`verification2/overview-audit-note.md`, 19 November 2026). The five provenance paragraphs of the appendix that cite the audit were compared with the audit by a sub-agent of the author of the paper and then read against the audit by the author. No statement and no proof of the appendix was changed. Version 3 of the note (Section 12, point 2) agrees with the point on finding F1 below.''')

# ---------------- paper_sources
rep('checks/paper_sources.txt',
'''0000000000000000000000000000000000000000000000000000000000000000 0 verification2/overview-audit-note.md''',
'''7e80d2a0724dad9efc4b3701edd0f2c348f4e8178ef1f93e4ac00300faabe684 51323 verification2/overview-audit-note.md
b2c2e297b84f5aa63583b5ab2a16642703bcb1a5b8999c673040f4f3afb2ed58 17318 verification2/overview-audit-note-v3-add.zip''')
print('ALL OK')
