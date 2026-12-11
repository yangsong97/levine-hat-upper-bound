#!/usr/bin/env python3
# upd_main120.py : stage 10, part 6: the records.  One wording in Section 9.1 (whose diff); the list of errata (entry 76, the
# last column of entry 75, the head); Sections 6 and 7 of the report of the reductions agent; README.txt.
import hashlib, os
P = '/home/factory-user/work/hats/paper/'
S = os.environ['HATS_FOLDER']
b9 = open(S + 'verification2/paper-stage9-check.md', 'rb').read()
assert hashlib.sha256(b9).hexdigest() == '848a8c5e66b96c7b9658107babb833592f84e283cb1e46851e10db6e123bc986'
sv = open(S + 'literature/summary.md', 'rb').read()
assert hashlib.sha256(sv).hexdigest() == '5021ef9a2eab169896dab2044ec1b9768e90f997b9862449a2665ada6747a123'
# the passages that entry 76 quotes stand in the two documents
t9 = ' '.join(b9.decode().split()); tv = ' '.join(sv.decode().split())
for q in ('how the name of the author of [Y] is known: now from the page of the game in the public collection, through pull request #648',
          'a pointer to files added',
          'the head; the row of $57/160$ in Section 1.1; the heading and items 4 and 5 of Section 1.2.0; one item of a list in Section 1.2.1 and one parenthesis in Section 1.2.2, both taken out; one clause in each of the entries [Y], [Rug] and that of the announcing repository in Section 2',
          'states the correction rightly', 'By its head'):
    assert q in t9, q
for q in ('No bound and no other statement is changed.', 'added through pull request #648 from the account that owns the repository',
          'Details: `tao-repo/pr2-notes.md`; files: `tao-repo/pr2-checks.zip`.'):
    assert q in tv, q
buf = {}
def get(f):
    if f not in buf: buf[f] = open(P + f).read()
    return buf[f]
def rep(f, old, new, cnt=1):
    s = get(f); assert s.count(old) == cnt, (f, s.count(old), old[:90])
    buf[f] = s.replace(old, new)
def app(f, anchor, add):
    rep(f, anchor, anchor + add)

# ---------------------------------------------------------------- s9-status.tex : whose diff
rep('s9-status.tex', "does not name two of the places that its own diff of versions 7 and 9 shows as changed, neither of them a bound (entry 76 of the list of errata)",
    "does not name two of the places that Verifier 2's diff of versions 7 and 9 shows as changed, neither of them a bound (entry 76 of the list of errata)")

# ---------------------------------------------------------------- the list of errata
f = 'checks/source-errata.src.md'
rep(f, '**Count: 75 numbers, 73 errata.** Numbers 36 and 37 are withdrawn and keep their numbers. **This is version 13 of the list. Changes against version 12** (of 10 December 2026, 21:34 UTC; 75 numbers, 73 errata): no entry is changed; one sentence is added to the first paragraph of the list, on who "the author of the paper" is in it.',
    '**Count: 76 numbers, 74 errata.** Numbers 36 and 37 are withdrawn and keep their numbers. **This is version 13 of the list. Changes against version 12** (of 10 December 2026, 21:34 UTC; 75 numbers, 73 errata): new: no. 76 (the head of version 9 of the survey of the literature agent, which the paper quotes, does not name two of the places that are changed against version 7; found by Verifier 2 in its check of stage 9 of the paper; no bound is changed, and nothing depends on it); no. 75 (last column: at the head of its check of stage 9 Verifier 2 states the correction and finds the entry right); one sentence is added to the first paragraph of the list, on who "the author of the paper" is in it. Nothing else is changed.')
old75 = "the report stays as it is, and its check of stage 9 is to state the correction in its head). The log read by me; the rows of the table counted by me in the source of stage 8 (89, of which 9 are members of archives). |"
new75 = "the report stays as it is, and its check of stage 9 is to state the correction in its head). The log read by me; the rows of the table counted by me in the source of stage 8 (89, of which 9 are members of archives). Its check of stage 9 (`verification2/paper-stage9-check.md`, {sha:verification2/paper-stage9-check.md}) states the correction at its head and says of this entry, in version 12 of the list, that it \"states the correction rightly\". |"
rep(f, old75, new75)
E76 = r'''| 76 | `literature/summary.md`, version 9 ({sha:literature/summary.md}) | The head, paragraph "Changes in versions 8 and 9", last sentence | "No bound and no other statement is changed.", after a list of what versions 8 and 9 change against version 7: the announcing repository is named by account, commit and date only; remarks on affiliations of named persons are left out; the row of $57/160$ of Section 1.1 and item 5 of Section 1.2.0 are brought up to date | Incomplete as worded. By the diff of version 7 against version 9 that Verifier 2 made, two more places are changed, which the list does not name: the entry [Y] of Section 2 ("how the name of the author of [Y] is known: now from the page of the game in the public collection, through pull request #648") and item 4 of Section 1.2.0 ("a pointer to files added"). The changed places by that diff: "the head; the row of $57/160$ in Section 1.1; the heading and items 4 and 5 of Section 1.2.0; one item of a list in Section 1.2.1 and one parenthesis in Section 1.2.2, both taken out; one clause in each of the entries [Y], [Rug] and that of the announcing repository in Section 2". No number of a bound is changed. | Verifier 2, 10 December 2026, in its check of stage 9 of the paper (`verification2/paper-stage9-check.md`, {sha:verification2/paper-stage9-check.md}, Section 3 and remark R9-2) | Nothing. The paper (Section 11) gives the list and the sentence as what the head says, with the words "By its head", and no sentence of the paper rests on the two places. By the same diff, the sentences of Section 11 that Verifier 2 had held against version 7 rest on lines that are unchanged in version 9. | Not confirmed by the author of the survey (the documents of the literature agent are frozen until the release). I have no copy of version 7 and did not repeat the diff. Read by me in version 9: the entry [Y] of Section 2 has the clause "added through pull request #648 from the account that owns the repository", and item 4 of Section 1.2.0 has the sentence "Details: `tao-repo/pr2-notes.md`; files: `tao-repo/pr2-checks.zip`." before its last sentence. |'''
assert '\n' not in E76
s = get(f); L = s.split('\n')
i75 = [i for i, l in enumerate(L) if l.startswith('| 75 |')]; assert len(i75) == 1 and not any(l.startswith('| 76 |') for l in L)
assert L[i75[0] + 1] == ''
L.insert(i75[0] + 1, E76); buf[f] = '\n'.join(L)

# ---------------------------------------------------------------- checks/mk_report_b_parts.py : Section 6
f = 'checks/mk_report_b_parts.py'
app(f, '''stage 9: "... and (A) and (C) are by two agents of this project (on the relation of the project to the author of that repository see Section 11)"''',
    '''; stage 10: "... and (A) and (C) are by two agents of this project, which the author of that repository, who is the author of this paper, started and directed (Section 11)"''')
rep(f, "row('s9-status.tex', 'that person is its author',", "row('s9-status.tex', 'Its author is the author of this paper, who started and directed this project',")
app(f, '''stage 9: the first of these sentences is now "By the statement of the person who started this project, that person is its author; the project has not verified this in another way (Section 11)."''',
    r'''; stage 10: it is now "Its author is the author of this paper, who started and directed this project (the author\'s own statement; Section 11)."''')
app(f, '''\'"claimed in November 2026 in an earlier public repository [Y] that has not been reviewed"''',
    '''; stage 10: "claimed in November 2026 in an earlier public repository of the author of this paper [Y], which has not been reviewed"''')
app(f, '''(three pull requests to the repository teorth/optimizationproblems that were opened from the account yangsong97)''',
    r'''; stage 10: the sentence is now "The author of [Y] is the author of this paper, who started and directed the project in which the paper was written. This is the author\'s own statement; the agents of the project have not verified it in another way, and a public record agrees with it: ...", with the same record''')
rep(f, '| place (source, line) | stage 7 | stage 8, and stage 9 where it differs (stage 10 as stage 9) |', '| place (source, line) | stage 7 | stage 8, and stages 9 and 10 where they differ |')
rep(f, 'The paper says nothing on who its own authors are; the line of authors of the title page is a macro with the value "[authors: to be decided]". The lines are those of the sources of stage 10.',
    'In stage 10, by decisions of the person who started the project (10 December 2026, passed on by the orchestrator), the title page names that person as the author of the paper ("Yang Song, with AI assistance (Factory Droid)"), and the paper says that the author of [Y] is the author of this paper. It gives this as the author\\\'s own statement, which the agents of the project have not verified in another way, and it keeps the sentence on the public record. It still says that the audit and the rerun are not checks independent of that author, that the text, the proofs and the programs were produced by AI agents, and that no human has verified the mathematics; a new sentence of the title page says that the named author started and directed the project and has not verified the proofs. Since stage 10 the paper calls the agent that wrote it, the reductions agent, the writer of the paper. The lines are those of the sources of stage 10.')
# Section 7: the first five items
s = get(f)
a = s.index('tail += """## 7. Open when the stage was closed\n\n'); b = s.index('- Appendix B, [GAP 2] (Section 5 above)')
assert a < b and s[a:b].count('\n- ') == 5 and s[a:b].startswith('tail += """## 7. Open when the stage was closed\n\n- The line of authors of the paper')
NEW7 = r'''tail += """## 7. Open when the stage was closed

- The line of authors, the licences and the place of the release were decided on 10 December 2026 by the person who started the project, and stage 10 has them (Section 6 above; `paper/changes.md`, Section 13, items 1 to 4). That the author of the paper is the author of [Y] is the author's own statement; no agent of the project has verified it in another way. The named author has not verified the proofs, and no other human has; the title page says so. The repository of the release, `yangsong97/levine-hat-upper-bound` on GitHub, was public and empty when the reductions agent looked at it on 10 December 2026 at 22:16 UTC; the release was not published when the stage was closed.
- The bound of this paper is no longer the lowest value announced: Section 11 of the paper gives the state of 10 December 2026. The manuscript behind the announced value $\\frac{449}{1280}$ is not public, and nobody in the project has read it. The reductions agent (the writer of the paper) has read neither the preprint of F. Ruget nor its program; what the paper says of them is taken from two documents of the literature agent and, for the place of the program, from a look of the reductions agent at the public repository on 10 December 2026. These two documents and a note of the same agent are working documents; the paper says which of them the release holds (Section 10). By a remark of Verifier 2's check of stage 9 (R9-2) the head of version 9 of the survey does not name two of the places that differ from version 7; the paper quotes that head as the head, and the list of errata has the remark as entry 76. The literature agent has not confirmed that entry.
- The status board lists a bound without a computer that was found in this project, $\\frac{83}{224}$, which is below the bound of Heilman and Tamuz. The paper does not contain it; where the paper calls their bound the best without a computer, it says "in a public source" (finding S8-1 of the check of stage 8).
- The numbers of the paragraphs on the release (Section 10 and Appendix J of the paper) are those of version 3 of the record of the release agent, of 10 December 2026, for the build with stage 8; the folder held no newer record when stage 10 was closed. The reductions agent has not repeated the comparisons of the release agent, and a build with stage 10 will have other counts. The rule that the release holds what the paper cites as evidence (Section 10 of the paper) was not carried out when the stage was closed: of the 164 documents of the table of Section J.16, 51 were not in the build with stage 8 (`paper/checks/j16-not-in-release.txt`, version 3, computed by the reductions agent from the list of the files of that build). Of the 51, 44 are to be added as they stand in the table, 2 in the later version that the folder holds, 1 is released as an extract, and 4 stay out by the exceptions of Section 10, among them Verifier 2's check of stage 8 and its archive.
- Verifier 2 has made checks of stages 5 to 9 (`verification2/paper-stage5-check.md` to `verification2/paper-stage9-check.md`): by its own comparisons of the sources no statement and no proof changed against stage 4. The paper has no report of a second agent on stage 10: Verifier 2's comparison of stage 10 with stage 9 is made after the stage is closed and is to be published beside the paper in the release (`verification2/paper-stage10-check.md`). Stage 10 is stage 9 with the changes of `paper/changes.md`, Section 13: the two findings of the check of stage 9 and its remarks R9-1 and R9-3 are answered in the text, its remark R9-2 is entered in the list of errata, the check is reported, and the line of authors, the licence and the place of the release are entered. No numbered statement and no proof is among the changes (computed by the reductions agent), and `paper/changes-stage10-wording.md` has the old and the new wording of every changed paragraph.
'''
buf[f] = s[:a] + NEW7 + s[b:]

# ---------------------------------------------------------------- checks/mk_report_b.py : the head
rep('checks/mk_report_b.py', "o.append('Owner: reductions agent. State: %s UTC, %s, by the machine clock of the reductions agent. This report belongs to stage 10",
    "o.append('Owner: reductions agent (since stage 10 the paper calls it the writer of the paper; the author named on its title page is the person who started and directed the project). State: %s UTC, %s, by the machine clock of the reductions agent. This report belongs to stage 10")

# ---------------------------------------------------------------- README.txt
f = 'README.txt'
rep(f, "checks/j16-not-in-release.txt, made once, on 10 December 2026, and published in\n                                        the folder as paper/checks/j16-not-in-release.txt)",
    "checks/j16-not-in-release.txt, made for stage 9 and made again for stage 10,\n                                        on 10 December 2026, and published in the folder as\n                                        paper/checks/j16-not-in-release.txt; since stage 10 it marks the rows that are\n                                        not to be added to the release)")
rep(f, "with their state, and the lists of checks of its writer. These notes are records of the author's side.",
    "with their state, and the lists of checks of its writer. These notes are records of the side of the reductions agent.")
rep(f, "(patch-*.py with patch-*-changes.md were written by sub-agent tasks of the author and applied\n              by the author; upd_*.py were written by the author)",
    "(patch-*.py with patch-*-changes.md were written by sub-agent tasks of the reductions agent and\n              applied by it; upd_*.py were written by the reductions agent)")

for f_, s_ in buf.items():
    open(P + f_, 'w').write(s_)
print('upd_main120 applied:', sorted(buf))
