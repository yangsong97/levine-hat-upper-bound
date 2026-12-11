# Changes of stage 6 that were made by hand, beside the programs upd_main82a.py to upd_main87.py

All of 19 November 2026, between 04:25 and 04:40 UTC, by the author of the paper. None is in a numbered statement or a proof.

1. `checks/source-errata.src.md`, second new note at the end: "`designs/treecheck2p-W-range.md`, Section 7, item 5" was written by upd_main82e.py and corrected by hand to "Section 2.6, item 5" before the list was generated (the item is in Section 2.6 of that document, line 174).
2. `checks/aJ-tpl-3.tex`, table of Claim C9: the header row that upd_main82d.py wrote ("The audits of the structure agent and of Verifier 2 of their own programs (19 November 2026), and the second reading of the second") was too wide for the table and was shortened by hand to "Two audits by the authors of programs (19 November 2026), and one second reading"; upd_main84.py then changed "one second reading" to "two second readings".
3. `aG-trees.tex`, paragraph "The second reading of that audit": the path `literature/designs-integer-ranges-reading.md` was given break points by hand (an overfull line in the first test build).
4. `/tmp/upd_main83.py` itself: one assertion of the program was too strict and was corrected before the program was run; the program in this directory is the corrected one.
5. `checks/changes-stage6-base.md` (the text of Section 9 of `changes.md`) was written as a file, not by a program.
6. `s7-claims.tex`, Claim C1, the new passage on the two readings: upd_main84.py wrote the macro `\cA`, which is defined in Appendix B only; it was replaced by hand by `\mathcal A` after the first build of the stage stopped at that place.
