Source of the paper "An upper bound for the two-player hat game of Levine" (file paper/hat-game-bound.pdf)
Stage 11 of 10 December 2026 (the version for the public release: stage 10 with the finding and the remarks of
Verifier 2's comparison of that stage worked in; stage 10 was stage 9 with Verifier 2's check of that stage
worked in; stage 9 was stage 8 with the check of that stage worked in; stage 8 was stage 7 with Verifier 2's short
check of that stage worked in and with the changes for the public release of the proofs and programs). Written by the reductions agent of the project, an AI agent (in the paper since
stage 10: the writer of the paper). The author named on the title page since stage 10 is the person who started and
directed the project. In the records of stages 1 to 9 (changes.md, the wording files, the notes, diffs/, patches/)
"the author of the paper" and "the author" of a change or of a check mean the reductions agent.

Build
  ~/tex/tectonic --keep-logs main.tex      (Tectonic; two passes are made automatically)
  main.tex inputs preamble.tex, s1-intro.tex ... s12-outlook.tex, aA-descent.tex ... aI-level7.tex,
  aJ-computations.tex (which inputs aJ-computations-2.tex and aJ-computations-3.tex) and aJ-docs.tex.
  standalone-X.tex compiles one appendix alone (references to other parts show as ??).

Where the programs find the files of the project
  The programs under checks/ read the files of the project from a copy of its shared folder. Its place is not written
  in the sources (the path contains the identifier of the folder); set it in the environment:
    HATS_FOLDER      the directory docs/ of the copy, with a slash at the end (all programs that read the folder)
    HATS_SPACE       the identifier of the shared space, for the command "droid space" (checks/fill_status.py)
    HATS_TRANSCRIPT  the copy of the session transcript of the solvers agent (checks/d4search_states_transcript.py)
  Since stage 8 no file of this archive names a session, a machine or the folder by its identifier. In the notes and
  in the records of earlier stages (changes-stage5-wording.md, diffs/, patches/, checks/prepared-solvers-states.md)
  an identifier is replaced by a description in square brackets; nothing else is changed in them. The patches are
  records and are not meant to be run again.

Generated files (do not edit by hand)
  aJ-computations.tex, aJ-computations-2.tex, aJ-computations-3.tex
        by checks/gen_aJ.py from checks/aJ-tpl-0.tex ... aJ-tpl-5.tex; every row of a table of files is computed
        from the files of the shared folder; log checks/gen_aJ.log; manifests artifacts.sha256 (files) and
        artifacts-members.sha256 (members of archives). A document that has a later version in the folder than the
        one the paper names keeps its line (checks/pinned.txt; the log names each such file).
  aJ-docs.tex   by checks/gen_aJ_docs.py from checks/paper_sources.txt (sizes and sha256 of the internal documents).
  the four macros at the head of s9-status.tex   by checks/fill_status.py (version, time and sha256 of STATUS.md;
        it also checks that every sentence that Section 9 quotes from caveat (xi) stands in that file).
  the number of files of the manifest in s10-repro.tex   by checks/fill_manifest.py.
  reformulations.md   by checks/mk_reformulations.py from checks/reformulations-base.md and the lists (a) of aX-notes.md.
  source-errata.md    by checks/mk_errata.py from checks/source-errata.src.md.
  changes.md          by checks/mk_changes.py, which writes Sections 7 to 14 (stages 4 to 11) to changes.md; Sections 1
                      to 6 (stages 1 to 3) are the file changes-stages1-3.md, written in stage 10 and kept since (the
                      whole record has more than 256 KiB, the most that the folder takes for a text document);
                      its Section 7 (stage 4) by checks/mk_changes4.py from
                      checks/changes-stage4-base.md; changes-stage4-wording.md by the same program with checks/sdiff.py;
                      its Section 8 (stage 5) by checks/mk_changes5.py from checks/changes-stage5-base.md, which also
                      writes changes-stage5-wording.md (old and new wording against the sources of stage 4);
                      its Section 9 (stage 6) by checks/mk_changes6.py from checks/changes-stage6-base.md, which also
                      writes changes-stage6-wording.md (old and new wording against the sources of stage 5);
                      its Section 10 (stage 7) by checks/mk_changes7.py from checks/changes-stage7-base.md, which also
                      writes changes-stage7-wording.md (old and new wording against the sources of stage 6);
                      its Section 11 (stage 8) by checks/mk_changes8.py from checks/changes-stage8-base.md, which also
                      writes changes-stage8-wording.md (old and new wording against the sources of stage 7);
                      its Section 12 (stage 9) by checks/mk_changes9.py from checks/changes-stage9-base.md, which also
                      writes changes-stage9-wording.md (old and new wording against the sources of stage 8);
                      its Section 13 (stage 10) by checks/mk_changes10.py from checks/changes-stage10-base.md, which
                      also writes changes-stage10-wording.md (old and new wording against the sources of stage 9);
                      its Section 14 (stage 11) by checks/mk_changes11.py from checks/changes-stage11-base.md, which
                      also writes changes-stage11-wording.md (old and new wording against the sources of stage 10).
  report-b.md         (file paper/report-b.md of the folder) by checks/mk_report_b.py.

Checks (each prints its result; all were run for this stage)
  checks/paper_numbers.py    the arithmetic of the bound and the decimals printed in the paper
  checks/labels.py           labels, references, citations
  checks/comp_claims.py      every Computation of the appendices is assigned to a claim of Section 7
  checks/stmt_diff.py OLD NEW FILE...   statements and proofs of two states of a source file
  checks/sdiff.py OLD NEW FILE...       old and new sentences of the changed paragraphs
  checks/wdiff.py OLD NEW               differences word by word
  checks/wc_pdf.py FILE                 pages and words of the PDF
  checks/bare_author.py [--write]       the places where "the author", "the author's" or "the authors" stands without "of"
                                        after it, with the meaning of each from the table checks/bare-author-meanings.tsv
                                        (output checks/bare-author-list.txt; new in stage 11)
  checks/d4_build_logs.py               the field "coupled=" in the shard logs of the three builds of the level-4 list
  checks/j16_not_in_release.py TREE     the documents of the table of Section J.16 that a build of the public release does
                                        not hold (TREE: the list of the files of the build; output
                                        checks/j16-not-in-release.txt, made for stage 9 and made again for stage 10,
                                        on 10 December 2026, and published in the folder as
                                        paper/checks/j16-not-in-release.txt; since stage 10 it marks the rows that are
                                        not to be added to the release)
  checks/d4search_states_transcript.py  the states of d4search.cpp of 11 November in the copy of the transcript of the
                                        solvers agent's session (output checks/d4search_states_transcript.out; the copy
                                        is outside the folder of documents and grows with the session)

Notes of the appendices
  aA-notes.md ... aJ-notes.md: for each appendix the list of reformulations against its sources, the [GAP] marks
  with their state, and the lists of checks of its writer. These notes are records of the side of the reductions agent.

Directories
  checks/     the programs above, their inputs and logs
  diffs/      diff -u of every source file against the stage before (X.stage3.diff: against stage 3;
              X.stage4.diff: against stage 4; X.stage5.diff: against stage 5; X.stage6.diff: against stage 6;
              X.stage7.diff: against stage 7; X.stage8.diff: against stage 8; X.stage9.diff: against stage 9;
              X.stage10.diff: against stage 10)
  patches/    the programs that applied the changes of 18 to 20 November and of 10 December to the working copy, each with its list of
              changes (patch-*.py with patch-*-changes.md were written by sub-agent tasks of the reductions agent and
              applied by it; upd_*.py were written by the reductions agent)

Files next to the paper in the shared folder (paper/)
  changes.md, changes-stages1-3.md, changes-stage4-wording.md, changes-stage5-wording.md, changes-stage6-wording.md,
  changes-stage7-wording.md, changes-stage8-wording.md, changes-stage9-wording.md, changes-stage10-wording.md,
  changes-stage11-wording.md,
  reformulations.md,
  source-errata.md,
  report-b.md, s0-table.md, outline.md, stage4a-appendixB.zip (Appendix B as published ahead of stage 4),
  reviews.zip, checks/.
