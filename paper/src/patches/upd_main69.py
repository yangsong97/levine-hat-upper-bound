P = '/home/factory-user/work/hats/paper/'
def rep(f, old, new, cnt=1):
    s = open(P+f).read()
    c = s.count(old)
    assert c == cnt, (f, c, old[:90])
    s = s.replace(old, new)
    open(P+f, 'w').write(s)
    print('ok', f, cnt, old[:60].replace('\n',' '))
B='checks/changes-stage4-base.md'
s=open(P+B).read()
i=s.index('4. **State of all [GAP] marks after stage 4.**'); j=s.index('5. **The repository cited as [Y].**')
new='''4. **State of all [GAP] marks after stage 4** (the marks stand in the text of the appendices at the lines given, and in the notes files `aX-notes.md`).
   - Appendix A: [GAP 1] (Remark A.6) was settled in stage 2: the node form of Lemma S0 without its hypothesis is false (erratum no. 1), and Lemma A.5 (d) states the hypotheses.
   - Appendix B (`aB-inputs.tex`): [GAP 1] (line 425), [GAP 3] (line 612) and [GAP 4] (line 552) record sentences of other documents that are out of date or said too much; the paper follows the later documents, and nothing is open in the paper. [GAP 2] (line 183) is a limit of the record that stays: the runs of record of 11 November of the second program for $\\max H_4$ have no stored log; what exists is the rerun by the author of the program.
   - Appendix C (`aC-search.tex`): [GAP 1] (line 796; Step (D4) occurs in runs K and J, and two reports said it does not occur; the branch has been tested since, erratum no. 21), [GAP 2] (line 634; two properties of the program are arguments about the code, not reproduced in the paper; stays), [GAP 3] (line 472; three group facts that the sources use without a written proof; proven in the paper), [GAP 4] (line 876; the two copies of run J were not made on disjoint sets of machines; the author of the condition has stated how it is to be read). All four are as in the draft of stage 3.
   - Appendix D: no mark in the text; the two gaps of its review were repaired in stage 2.
   - Appendix E (`aE-twotop.tex`): [GAP 1] (line 145) and [GAP 3] (line 517) are closed by the table of versions of Verifier 2; [GAP 2] (line 265) is closed for the data files (programs of other agents inside the changed archives were not compared line by line).
   - Appendix F1: 1 narrowed, 2 closed, 3 unchanged, 4 as in item 3 above, 5 unchanged.
   - Appendix F2: 1 and 2 closed, 3 narrowed (item 2 above).
   - Appendix G: 1, 2, 5, 6 closed (2 as a question of fact: which report verifies rules (D) and (F)); 3 and 4 unchanged (a status line of a source that was not updated; the letter (S)).
   - Appendices H, I and J: no mark.
'''
s=s[:i]+new+s[j:]
open(P+B,'w').write(s)
print('item 4 rewritten')
