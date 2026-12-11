P='/home/factory-user/work/hats/paper/checks/source-errata.src.md'
s=open(P).read()
old1="**Count: 52 numbers, 50 errata.**"
assert s.count(old1)==1
s=s.replace(old1,"**Count: 53 numbers, 51 errata.**")
old2="new: no. 52 (the incomplete list of lines in Section 9.1 of the same audit, which no. 35 had copied);"
assert s.count(old2)==1
s=s.replace(old2, old2+" new: no. 53 (a cell of the table of Verifier 2's audit of the overview: the words \"except that the cited reports exist\", which fit two of the four rows that they are written for; from version 3 of the note of its author);")
L=s.split('\n')
idx=[i for i,l in enumerate(L) if l.startswith('| 52 |')]
assert len(idx)==1
row = ('| 53 | `verification2/overview-audit.md` ({sha:verification2/overview-audit.md}) | Section 2, the table, row "Sec. 3 table" (line 31 of the file) | "not examined, except that the cited reports exist", for the rows $\\frac{83}{224}$, $\\frac{81}{224}$, $\\frac{57}{160}$ and $\\frac{17}{48}$ of the table of bounds of the overview | The second half fits two of the four rows. The overview of 12 Nov named a report as second-agent verification for $\\frac{83}{224}$ (`structure/verification-reductions.md`, Part 1) and for $\\frac{17}{48}$ ("audit of the external code", which is `literature/audit-17-48.md`); for $\\frac{81}{224}$ and $\\frac{57}{160}$ it said "two codes" and named no report, so that none could exist. For $\\frac{17}{48}$ the author of the audit had, by its records, the 14 heading lines of the report and its name in a directory list, and did not read it. For all four rows the true statement is the first half, "not examined", as Section 6 of the audit says (line 103). | A sub-agent of the author of the paper noticed that the half sentence is content of the kind "read" in a place that the paper quoted; what it covers was established by Verifier 2, the author of the audit (`verification2/overview-audit-note.md`, version 3, {sha:verification2/overview-audit-note.md}, Section 7, cell 24, and Section 12, point 1) | No verdict. Stage 3 of the paper quoted the whole cell for $\\max H_4$ and for $\\max H_5\\le\\frac{17}{48}$ (Appendix B, Computation `comp:H4`, and Section 9, item (v)). From stage 4 on the paper quotes "not examined" and says what the second half covers. | Verifier 2, the author of the audit (the note). The two rows of the overview were looked up by me in my copy of the overview of that day (18,309 bytes, sha256 752e00071fa50276b6489df32dc64f878a775c4154f59f4f56204a0fb2980876, the value that the note gives for the copy of Verifier 2): "two codes"; "audit of the external code; two engines of ours". |')
L.insert(idx[0]+1,row)
open(P,'w').write('\n'.join(L))
print('ok rows', sum(1 for l in L if l[:2]=='| ' and l[2:4].strip().isdigit()))
