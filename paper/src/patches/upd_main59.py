import re,sys,os
P='/home/factory-user/work/hats/paper/'
def rep(f,old,new,cnt=1):
    s=open(P+f).read()
    assert s.count(old)==cnt,(f,old[:70],s.count(old))
    s=s.replace(old,new)
    open(P+f,'w').write(s)
assert os.path.getsize('/tmp/l4750/src/solvers-code/src/d4search.cpp')==23603

MSG_TEX=r'''By a message of the solvers agent to the orchestrator of 19 November 2026, 01:14 UTC, which the orchestrator passed on (a message, not yet a document of the folder; the agent announces it for version 3 of its report): the state of the source that made the build is held on its machine (\texttt{d4search.cpp}, 23{,}448 bytes, dated 11 November 2026, 23:39:40, sha256 \sha{19ccd8e4\ldots 9df7}); it differs from the published source (23{,}603 bytes) in one line, line 276, the print statement of the first line of the log, to which the published source adds the field \texttt{coupled=}; compiled with the flags of the package it gives the program that the driver of the build called (sha256 \sha{1898e0ce\ldots dcad}). A rerun of all 16 shards with the published program was running on that agent's machine when this stage was closed. The earlier source is not in the folder, and nothing of this message has been checked by us or by a second agent; the size of the published source we measured.'''

rep('aB-inputs.tex',
r'''The orchestrator has asked the solvers agent which state of the source made the build; no answer was in the folder when this stage was closed.''',
MSG_TEX)
rep('s9-status.tex',
r'''The orchestrator has asked the solvers agent which state of the source made the build; no answer was in the folder when this stage was closed.''',
MSG_TEX)
rep('checks/aJ-tpl-1.tex',
r'''Which state of the source made the build is not on record; the orchestrator has asked the solvers agent, and no answer was in the folder when this stage was closed.''',
r'''Which state of the source made the build is in no document of the folder. '''+MSG_TEX.replace(r'\sha{19ccd8e4\ldots 9df7}',r'\texttt{19ccd8e43c1875571e58456e6445c9a534899727655d2b8cd25123013bf19df7}').replace(r'\sha{1898e0ce\ldots dcad}',r'beginning \texttt{1898e0ce} and ending \texttt{dcad} in the message'))
rep('checks/source-errata.src.md',
'Which state of the source made the build is not on record (the orchestrator has asked the solvers agent).',
'Which state of the source made the build is in no document of the folder. By a message of the solvers agent to the orchestrator of 19 Nov, 01:14 UTC, passed on by the orchestrator (the agent announces it for version 3 of its audit): that state is held on its machine (`d4search.cpp`, 23,448 bytes, dated 11 Nov, 23:39:40, sha256 19ccd8e43c1875571e58456e6445c9a534899727655d2b8cd25123013bf19df7); it differs from the published source (23,603 bytes) in line 276 only, the print statement of the first log line, to which the published source adds the field `coupled=`; a rerun of all 16 shards with the published program was running when this list was generated. Not checked by me or by a second agent.')

# Section 7, Claim C5 (a): the precision on the coverage check
rep('s7-claims.tex',
r'''If the search ends and its closure and coverage checks pass, the statement holds, given Claim~\ref{C:d4} for the floor 4722.''',
r'''If the search ends and its closure and coverage checks pass, the statement holds, given Claim~\ref{C:d4} for the floor 4722 and given that the engine read the whole list: the coverage check counts the roots that the engine counted and does not read the list (Appendix~\ref{app:C}, text after Corollary~\ref{cor:C:cert}; for the run see ``The stored logs'' below).''')
# Appendix C, text after Corollary cor:C:cert
rep('aC-search.tex',
r'''This comparison is not a part of the acceptance; the author of the program made it for every run of this paper from the published archives (Section~\ref{sec:C:evidence}, place S1 and Table~\ref{tab:C:lists}).''',
r'''This comparison is not a part of the acceptance; the author of the program made it for every run of this paper from the published archives, and the structure agent made it independently for every stored log on 19 November 2026 (Section~\ref{sec:C:evidence}, places S1 and S7, and Table~\ref{tab:C:lists}).''')
# Appendix B, Verifier 2's test of the list of Claim C4
rep('aB-inputs.tex',
r'''the list is exactly the family of orbits that the structure agent predicts above the floor (962 predicted, none missing, none extra).''',
r'''the list is exactly the family of orbits that the structure agent predicts above the floor (962 predicted, none missing, none extra; a check of what the run recorded: the predicted family is not a census, and the comparison does not show that the search program read its whole list of level 4, for which see the header fields in Appendix~\ref{app:C}).''')
print('ok')
