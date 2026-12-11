import re
P = '/home/factory-user/work/hats/paper/'
def rep(f, old, new, cnt=1):
    s = open(P+f).read() if not f.startswith('/') else open(f).read()
    c = s.count(old)
    assert c == cnt, (f, c, old[:90])
    s = s.replace(old, new)
    open(P+f if not f.startswith('/') else f, 'w').write(s)
    print('ok', f, cnt, old[:60].replace('\n',' '))
rep('checks/changes-stage4-base.md', "The check arrived while stage 3 was being built; the table of Lemma S0 was corrected at once, the other findings are answered in stage 4.", "The check arrived after stage 3 was published (its finding 9 names a version of a file of 22:41 UTC on 18 November); the table of Lemma S0 was corrected on 18 November at 23:29 UTC (version 2), and the other findings are answered in stage 4.")
s=open(P+'main.tex').read()
i=s.index('\\textbf{State of this draft'); j=s.index('\\end{minipage}',i)
box=r"""\textbf{State of this draft (stage 4 of 19 November 2026, 00:00 UTC by the clock of the author's machine).} \emph{Released for checking:} the whole paper. New in this stage: Sections~\ref{sec:claims} to~\ref{sec:outlook} and Appendices~\ref{app:B}, \ref{app:C} and~\ref{app:J}; Appendix~\ref{app:B} was published ahead of the stage, on the same day at 01:53 UTC. \emph{Changed since stage 3 in the parts released before:} no statement; two proofs, in one sentence each (the step ``Level 7'' of the proof of Theorem~\ref{thm:main}, and the proof of Lemma~\ref{lem:I}); two sentences of Section~\ref{sec:level5}; provenance paragraphs of Appendices~\ref{app:A}, \ref{app:D}, \ref{app:E}, \ref{app:H} and~\ref{app:I}; and, in Appendices F1, F2 and~\ref{app:G}, paragraphs on evidence and provenance, the tables of files, and the last section of Appendix~\ref{app:G} on the limits of the checker programs. The file \file{paper/changes.md}, Section 7, lists every change, and \file{paper/changes-stage4-wording.md} gives the old and the new wording of each changed paragraph. Section~\ref{sec:status} and Appendix~\ref{app:J} describe the records of the project as they stood at the times named there; reports were still arriving when the stage was closed, and what was open is marked. A mark such as \textsuperscript{\textsf{\scriptsize[R\,A.3]}} points to the list of reformulations that accompanies the paper.

"""
s=s[:i]+box+s[j:]
open(P+'main.tex','w').write(s)
print('box written; labels used:', sorted(set(re.findall(r'\\ref\{([^}]+)\}', box))))
# pack script
q=open('/tmp/pack_stage4.py').read()
old="for pat in ('a*-notes.md','a*-check*.py','aD-cuttest.cpp','CONVENTIONS.md','reformulations.md','source-errata.md','changes.md','s0-table.md','artifacts.sha256','artifacts-members.sha256','README.txt'):"
assert q.count(old)==1
q=q.replace(old,"for pat in ('a*-notes.md','a*-check*.py','aD-cuttest.cpp','CONVENTIONS.md','reformulations.md','source-errata.md','changes.md','changes-stage4-wording.md','s0-table.md','artifacts.sha256','artifacts-members.sha256','README.txt'):")
old="for f in sorted(glob.glob('/tmp/upd_main5[3-9]*.py')): cp(f,'patches/'+os.path.basename(f))"
assert q.count(old)==1
q=q.replace(old,"for f in sorted(glob.glob('/tmp/upd_main5[3-9]*.py')+glob.glob('/tmp/upd_main6*.py')+glob.glob('/tmp/upd_errata[89].py')): cp(f,'patches/'+os.path.basename(f))")
open('/tmp/pack_stage4.py','w').write(q)
