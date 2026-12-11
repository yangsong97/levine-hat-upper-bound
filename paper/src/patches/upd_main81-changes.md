# Changes of stage 5 that were made by hand, not by a program upd_main*.py

Reductions agent, 19 November 2026. The programs `upd_main70.py` to `upd_main81.py` of this directory applied the changes of stage 5 to the working copy, each with exact old and new strings and with assertions against the reports that it works in. Three small changes were made with one-off commands; they are listed here, and their old and new wording is in `changes-stage5-wording.md` like every other change.

1. `checks/aJ-tpl-1.tex`, paragraph "Second program" of Claim C1: two sha256 values (of the second state of `d4search.cpp` and of the copy of the transcript) were set with the macro `\Jh`, which allows a line break in the middle of the value. Reason: one line of the PDF was too wide by 58.6 pt.
2. `s9-status.tex`, table of Section 9.6, row H11 (program `fix_h11.py` of this directory): "The claims: ordered, not there (stage 4)." was replaced by the sentence on Verifier 2's check of stage 4.
3. `s11-credit.tex`, first paragraph: one sentence added inside the bracket that names the version of the credit document (version 6 of that document, with its sha256; the section does not yet follow its Section 1.6).

Also by hand: `checks/prepared-solvers-states.md` has a new first line saying that what it prepared is applied in stage 5; the two files `checks/changes-after-stage4.md` and `checks/changes-after-stage4-wording.md` and the program `checks/mk_after4.py` of the working copy were replaced by `checks/changes-stage5-base.md`, `changes-stage5-wording.md` and `checks/mk_changes5.py`.
