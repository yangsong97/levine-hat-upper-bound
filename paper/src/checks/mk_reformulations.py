#!/usr/bin/env python3
# mk_reformulations.py BASE.md OUT.md X:notes.md ... : append the lists (a) of the writers' notes to the list of reformulations.
# The marks of an appendix X are printed in the PDF as [R X.n]; the notes number them R1, R2, ... (or R X.n).
import re,sys
base=open(sys.argv[1]).read(); out=sys.argv[2]
titles={'A':'relaxation and descent','B':'the inputs below the main search','C':'the level-5 search','D':'top-blind partitions of level 5','E':'two top-blind restrictions','F1':'the pair theorems: the Q-bar test and kind D','F2':'the pair theorems: kinds E and F','G':'tree certificates','H':'the two statements at level 6','I':'level 7','J':'the computations'}
a=base.index('## Other appendices')
head=base[:a]
parts=[]
for arg in sys.argv[3:]:
    X,fn=arg.split(':',1)
    s=open(fn).read()
    m=re.search(r'(?m)^#+\s*\(?a\)?[^\n]*[Rr]eformulation[^\n]*\n',s)
    assert m,(X,'no list (a)')
    rest=s[m.end():]; n=re.search(r'(?m)^#+\s',rest)
    body=(rest[:n.start()] if n else rest).strip()
    body=re.sub(r'(?m)^(- \*\*|\| ?|\d+\. \*\*)R ?(?:%s\.)?(\d+)\b'%re.escape(X), lambda mm: mm.group(1)+'R '+X+'.'+mm.group(2), body)
    body=re.sub(r'(?m)^(\| ?)(\d+)( ?\|)', lambda mm: mm.group(1)+'R '+X+'.'+mm.group(2)+mm.group(3), body)
    cnt=len(set(re.findall(r'R %s\.(\d+)'%re.escape(X),body)))
    parts.append('## Appendix %s (%s)\n\nMarks in the PDF: [R %s.1] to [R %s.%d]. The list is the list (a) of the notes of the writer of the appendix (`%s` in the source archive), in the writer\'s words; labels such as `lem:E:proj` are the LaTeX labels of the statements.\n\n%s\n'%(X,titles[X],X,X,cnt,fn.split('/')[-1],body))
    print(X,cnt,'marks',len(body),'bytes')
open(out,'w').write(head+'\n'.join(parts)+'\n## Other parts\n\nAppendix J states no theorem and has no marks; its notes (`aJ-notes.md` in the source archive) say where its figures come from. Sections 7 to 12 have no marks: Section 7 states the claims in the words of this paper, and their sources are named in Appendix J.\n')
