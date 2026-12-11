# Patches upd_main97 to upd_main101: stage 8 of the paper

The patches are applied in this order to the working copy of stage 7 (the diff base of stage 8). No numbered statement and no proof is touched.

- `upd_main97.py` works in Verifier 2's short check of stage 7 (`verification2/paper-stage7-check.md`, sha256 4bf2c006...0483).
  - Finding S7-1: `aB-inputs.tex`, item "The two new programs, each read by the author of the other", case (d) of the tests of the structure agent's note: the clause "each gives the output of the right table" is replaced by sentences that keep the two programs apart.
  - Remark R7-1: `s7-claims.tex`, the text on evidence after Claim C1, and the box of `main.tex`: what Verifier 2 had confirmed by tests.
  - The two tests of Verifier 2 on its own program (its second reading of lines 147, 155 and 161 to 168; the run on the five tables of its addendum): `aB-inputs.tex`, `s9-status.tex`, `checks/aJ-tpl-1.tex`.
  - Sentences and rows that report the check: `main.tex` (the box, stage 8), `s9-status.tex` (Sections 9.1 and 9.6), `aB-inputs.tex`, `aC-search.tex`, `checks/aJ-tpl-0.tex`, `checks/aJ-tpl-1.tex`, `checks/paper_sources.txt`.
  - The list of errata, version 11: `checks/source-errata.src.md`, entries 73 and 74 (last column) and the head. No new number.
- `upd_main98.py` adapts the programs of the record to stage 8: `checks/changes-stage8-base.md` (Section 11 of `changes.md`), `checks/mk_changes.py`, `checks/mk_report_b.py`, `checks/mk_report_b_parts.py`, `README.txt`.
- `upd_main99.py` shortens the box of the title page. As `upd_main97.py` wrote it, the box was too long for the first page and moved to the second (seen in the first build of the stage, which was not published). The accounts of what stages 6 and 7 had worked in are drawn together into one sentence; the sentences on stage 8 are shortened and say the same.
- `upd_main100.py` repairs `checks/mk_report_b.py`, the program that writes `paper/report-b.md` after a publication. As `upd_main98.py` left it the program did not parse (an apostrophe inside a string in single quotes), and its Section 5 still named stage 7 for the lines of the [GAP] marks. Both were found by a dry run of the program on the files of the held build, before any publication of the stage.
- `upd_main101.py` (20 November 2026): the day of the close of the stage is no longer a constant of the sources. `checks/fill_status.py` writes it into a new macro `\STD` at the head of `s9-status.tex`; the two places of Section 9 that named 19 November 2026 as the day on which the status board was read use the macro; `checks/mk_changes8.py`, `checks/mk_report_b.py`, `checks/mk_report_b_parts.py` and `checks/gen_aJ_docs.py` take the day from the clock or from the macro; `checks/changes-stage8-base.md` says so. The script of the close sets the day in the box of the title page.

`checks/mk_changes8.py` was made from `checks/mk_changes7.py` by `/tmp/mk_tools8.py`, which also made the scripts of the close of the stage.
