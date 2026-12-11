#!/usr/bin/env python3
# upd_main111.py : stage 9, part 4: the records and the programs of the record.  The list of errata (version 12, new no. 75),
# Sections 6 and 7 of the report of the author (checks/mk_report_b_parts.py), README.txt.
P = '/home/factory-user/work/hats/paper/'
buf = {}
def get(f):
    if f not in buf: buf[f] = open(P + f).read()
    return buf[f]
def rep(f, old, new, cnt=1):
    s = get(f); assert s.count(old) == cnt, (f, s.count(old), old[:90])
    buf[f] = s.replace(old, new)

# ---------------------------------------------------------------- the list of errata
f = 'checks/source-errata.src.md'
rep(f, "**Count: 74 numbers, 72 errata.** Numbers 36 and 37 are withdrawn and keep their numbers. **This is version 11 of the list. Changes against version 10** (of 19 November 2026, 06:18 UTC; 74 numbers, 72 errata): no new number;",
    "**Count: 75 numbers, 73 errata.** Numbers 36 and 37 are withdrawn and keep their numbers. **This is version 12 of the list. Changes against version 11** (of 10 December 2026, 20:17 UTC; 74 numbers, 72 errata): new: no. 75 (a count in a sentence of Verifier 2's check of stage 8 of the paper that the log of its own program corrects; found when the report was worked into stage 9 of the paper; confirmed by its author). Nothing else is changed. **Changes of version 11 against version 10** (of 19 November 2026, 06:18 UTC; 74 numbers, 72 errata): no new number;")
s = get(f)
L = s.split('\n')
k = [i for i, l in enumerate(L) if l.startswith('| 74 |')]; assert len(k) == 1 and L[k[0] + 1] == '' and L[k[0] + 2].startswith('## Not errata')
row75 = ("| 75 | `verification2/paper-stage8-check.md` ({sha:verification2/paper-stage8-check.md}) | Section 6, the sentence on the table of files of Appendix B of the paper "
         "| \"89 rows; 78 rows of files equal in size and sha256 (77 by the program; the row of the copy of the earlier repository, printed in two parts, by hand\", and after the size and the sha256 of that row \"9 rows of members of archives equal, and 1 row that names\" the credit document in its version 6 "
         "| The three parts add up to 88 rows, not to 89. Right is: 79 rows of files equal (78 by the program, 1 by hand), 9 rows of members of archives equal, and 1 row that names version 6 of the credit document; 79 + 9 + 1 = 89. The log of the program of the report says so (`s8_filetable_B.log` in `verification2/paper-stage8-check.zip`, {sha:verification2/paper-stage8-check.zip}): \"equal in size and sha256: 78; different: 1; not found as a path of the folder: 10\". The 10 are the 9 rows of members and the row whose path is printed in two parts, which the report compared by hand. "
         "| reductions agent (the author of the paper), 10 December 2026, when it worked the report into stage 9 of the paper "
         "| Nothing. No verdict of the report rests on the two numbers, and each of the 89 rows was compared. The paper (stage 9, Section 9.1 and Appendix B) gives the count as 88 of the 89 rows equal to the folder or to the members of the archives and one row that names version 6 of the credit document. "
         "| its author, by a count of its own (its message to the orchestrator of 10 December 2026, 21:19 UTC, as the orchestrator passed it on to me: the numbers 78 and 77 of the sentence were carried over from its report on stage 7; the report stays as it is, and its check of stage 9 is to state the correction in its head). The log read by me; the rows of the table counted by me in the source of stage 8 (89, of which 9 are members of archives). |")
L.insert(k[0] + 1, row75)
buf[f] = '\n'.join(L)

# ---------------------------------------------------------------- checks/mk_report_b_parts.py
f = 'checks/mk_report_b_parts.py'
rep(f, "row('s9-status.tex', 'Its author is the person who started this project', ", "row('s9-status.tex', 'that person is its author', ")
rep(f, "what the project adds to the repository is a second derivation of the proofs, and programs that were written separately.\"')",
    "what the project adds to the repository is a second derivation of the proofs, and programs that were written separately.\"; stage 9: the first of these sentences is now \"By the statement of the person who started this project, that person is its author; the project has not verified this in another way (Section 11).\"')")
rep(f, "and they are not a confirmation that is independent of that author.\"')",
    "and they are not a confirmation that is independent of that author.\"; stage 9: the first of these sentences is now \"By the statement of the person who started this project, that person is the author of [Y]; the project has not verified this in another way.\", and a sentence follows on a public record that agrees with the statement and is not a proof of it (three pull requests to the repository teorth/optimizationproblems that were opened from the account yangsong97)')")
rep(f, "and (A) and (C) are by two agents of this project, which the author of that repository started\"')",
    "and (A) and (C) are by two agents of this project, which the author of that repository started\"; stage 9: \"... and (A) and (C) are by two agents of this project (on the relation of the project to the author of that repository see Section 11)\"')")
rep(f, "| place (source, line) | stage 7 | stage 8 and stage 9 |", "| place (source, line) | stage 7 | stage 8, and stage 9 where it differs |")
rep(f, "it also records the statement that the repository belongs to that person). The paper says nothing on who its own authors are;",
    "it also records the statement that the repository belongs to that person). In stage 9, on remark R8-4 of the check of stage 8 by Verifier 2, the paper gives this as the statement of that person, which the project has not verified in another way, and it names a public record that agrees with the statement and is not a proof of it (Section 11). The paper says nothing on who its own authors are;")
rep(f, "The licence and the place of the public release are open as well; the paper names neither.",
    "The licence and the place of the public release are open as well; the paper names neither. That the person who started the project is the author of [Y] is the statement of that person; nobody in the project has verified it in another way (remark R8-4 of the check of stage 8).")
rep(f, "what the paper says of them is taken from two documents of the literature agent.",
    "what the paper says of them is taken from two documents of the literature agent and, for the place of the program, from a look of the author at the public repository on 10 December 2026. These two documents and a note of the same agent are working documents; the paper says which of them the release holds (Section 10).\n- The status board lists a bound without a computer that was found in this project, $\\\\frac{83}{224}$, which is below the bound of Heilman and Tamuz. The paper does not contain it; where the paper calls their bound the best without a computer, it now says \"in a public source\" (finding S8-1 of the check of stage 8).")
rep(f, "are those of the record of the release agent of 10 December 2026, which was made from stage 7; the author of the paper has not repeated its comparisons, and a release that is built again from stage 8 will have other counts.",
    "are those of version 3 of the record of the release agent, of 10 December 2026, for the build with stage 8; the author of the paper has not repeated its comparisons, and a build with stage 9 will have other counts. The rule that the release holds what the paper cites as evidence (Section 10 of the paper, new in stage 9) was not carried out when the stage was closed: of the 162 documents of the table of Section J.16, 49 were not in the build with stage 8 (`paper/checks/j16-not-in-release.txt`, computed by the author from the list of the files of that build).")
rep(f, "- Verifier 2 has made short checks of stages 5, 6 and 7 (`verification2/paper-stage5-check.md`, `verification2/paper-stage6-check.md`, `verification2/paper-stage7-check.md`): by its own comparisons of the sources no statement and no proof changed against stage 4. No report of a second agent on stage 8 exists. Stage 8 is stage 7 with the changes of `paper/changes.md`, Section 11: the finding and the remark of the check of stage 7 are answered, the check is reported, and the changes for the public release are made. No numbered statement and no proof is among the changes (computed), and `paper/changes-stage8-wording.md` has the old and the new wording of every changed paragraph.",
    "- Verifier 2 has made checks of stages 5, 6, 7 and 8 (`verification2/paper-stage5-check.md`, `verification2/paper-stage6-check.md`, `verification2/paper-stage7-check.md`, `verification2/paper-stage8-check.md`): by its own comparisons of the sources no statement and no proof changed against stage 4. No report of a second agent on stage 9 exists. Stage 9 is stage 8 with the changes of `paper/changes.md`, Section 12: the three findings and four of the seven remarks of the check of stage 8 are answered, and the check is reported. No numbered statement and no proof is among the changes (computed), and `paper/changes-stage9-wording.md` has the old and the new wording of every changed paragraph.")

# ---------------------------------------------------------------- README.txt
f = 'README.txt'
rep(f, "  checks/d4_build_logs.py               the field \"coupled=\" in the shard logs of the three builds of the level-4 list\n",
    "  checks/d4_build_logs.py               the field \"coupled=\" in the shard logs of the three builds of the level-4 list\n"
    "  checks/j16_not_in_release.py TREE     the documents of the table of Section J.16 that a build of the public release does\n"
    "                                        not hold (TREE: the list of the files of the build; output\n"
    "                                        checks/j16-not-in-release.txt, made once, on 10 December 2026, and published in\n"
    "                                        the folder as paper/checks/j16-not-in-release.txt)\n")
for f, s in buf.items():
    open(P + f, 'w').write(s)
print('written', sorted(buf))
