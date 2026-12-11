import re,hashlib,os
P='/home/factory-user/work/hats/paper/'
S='/home/factory-user/.factory/spaces/[identifier of the folder]/docs/'
T={}
def load(f):
    if f not in T: T[f]=open(P+f).read()
    return T[f]
def rep(f,old,new,count=1):
    t=load(f); assert t.count(old)==count,(f,t.count(old),old[:80])
    T[f]=t.replace(old,new)
def between(f,start,end,new):
    t=load(f); assert t.count(start)==1,(f,'start',t.count(start),start[:80])
    i=t.index(start); j=t.index(end,i+len(start)); 
    T[f]=t[:i]+new+t[j+len(end):]
def shasplit(path):
    b=open(S+path,'rb').read(); h=hashlib.sha256(b).hexdigest()
    return f"{len(b):,}".replace(',','{,}'), h[:32]+r'\allowbreak '+h[32:], h

# ---------------- s7-claims.tex
f='s7-claims.tex'
between(f, r"By a message of the designs agent in the status log of the project (19 November 2026, 00:01 UTC; its report is awaited), the designs agent wrote",
 r"read them with its checker in Python.",
 r"On 18 November 2026 the designs agent wrote these two files again, with the byte counts and the sha256 values that its package names, and Verifier 2's last checker, run on the designs agent's machine, closed all 15 files, with 168{,}161 certificate entries and none invalid (version 2 of its report on its checkers). In the pass that is described below under ``Seventy runs'' it wrote the 5 streams of the UV class nodes again, and Verifier 2's last checker closed all 5. Both are reruns by the author of the generator. The reductions agent built trees of all 19 nodes with its own generator and read them with its checker in Python. Two of these trees, those of pair class 4 and of UV class 0, had no record but the line of their author. A sub-agent of the reductions agent wrote them again on 18 November 2026 with the published generator: they have the byte count and the sha256 of the stored line, and the reductions agent's published checker in C++ accepted them with the root made from the node line.")
between(f, r"(3) The other 78 trees of the reductions agent have no acceptance by a checker of another agent.",
 r"The statement does not rest on group (3).",
 r"(3) The other 78 trees of the reductions agent have no acceptance by a checker of another agent. All 78 were produced again with the published programs and read by the published checker of the reductions agent, 75 on 18 November 2026 and the other 3 in a run that ended on 19 November 2026; every result line equals its manifest line in the counts, the largest leaf bound, the byte count and the sha256. At the time these 3 had been read only by a state of that checker that was not published then, on another machine. The statement does not rest on group (3).")
rep(f, r"23 trees (17{,}143{,}437{,}295 bytes) were not read again.",
 r"Of the 23 trees that are not stored and whose line names the checker (17{,}143{,}437{,}295 bytes), the 3 of group (3) were written and read again in the run named there. The other 20 (5{,}238{,}976{,}232 bytes) were not read again by a checker of the reductions agent; each of them is one of the 35 streams of group (2).")
rep(f, r"Of the streams that were checked as they were produced and are not stored, only the 14 streams of (T14) have been measured. For the others the scale is bounded",
 r"Of the streams that were checked as they were produced and are not stored, two sets have been written again and measured: the 14 streams of (T14) (largest scale 8{,}256, at most 11 blocks) and the 147 streams of the designs agent's generator for this claim (largest scale 8{,}256, at most 13 blocks at a certificate entry). For the others the scale is bounded")
between(f, r"The second is a pass that the designs agent started on 18 November 2026 over the 147 streams of its generator for this claim.",
 r"Its result is awaited as version 2 of the designs agent's report on its checkers.",
 r"The second is a pass of the designs agent over the 147 streams of its generator for this claim (104 of (T80), 38 of (T178), 5 of (T19); 84{,}374{,}632{,}909 bytes), made on its own machine from 18 November 2026, 22:49 UTC, to 19 November 2026, 00:09 UTC. Every stream was produced again, and the same bytes went to a sha256, to two scanners, to the checker of the time and to Verifier 2's last checker; the complete outputs of both checkers are kept. By version 2 of the designs agent's report on its checkers, 147 of 147 streams have the byte count and the sha256 of the table of their package, were accepted by the checker of the time with the root matched, and were closed by Verifier 2's last checker, which read 6{,}952{,}187 certificate entries and 100 entries of rule (R) and found none invalid. The orchestrator read the logs of the pass with a script of its own and found the same numbers. It also compared the pass with the stored records of Verifier 2: byte count and sha256 are equal for the 104 streams of (T80), for the 38 children and for UV class 0; for the UV classes 1 to 4 the log of Verifier 2 holds no hash, and the counts of lines, nodes and leaves and the largest leaf bound are equal. The pass is a rerun by the author of the generator and of the checkers of the time, on that author's machine. It is not the run of record and cannot supply the output of the runs of record: that no checker output of the time is stored for the 70 runs stays true.")

# ---------------- aG-trees.tex
f='aG-trees.tex'
between(f, r"\emph{Not measured when this draft was closed:} the other streams of Claim~\ref{C:trees4725} that are not stored.",
 r"and no entry with a line \texttt{W} has more than 11 blocks.",
 r"\emph{Measured on 18 and 19 November 2026, on streams written again:} the streams of the designs agent's generator for Claim~\ref{C:trees4725} that are not stored. Its author wrote all 147 streams of that generator for the claim again (104 of (T80), 38 of (T178), the 5 UV class nodes of (T19)), each with the byte count and the sha256 of the table of its package, with two scanners and with \file{treechk6} in the pipe. The largest $W$ is 8{,}256, the largest weight is 8{,}256, no entry with a line \texttt{W} has more than 13 blocks, and the largest value of $126\cdot2^kW$ is 1{,}065{,}222{,}144; \file{treechk6} closed 147 of 147, with 6{,}952{,}187 entries with a line \texttt{W} and none invalid. The designs agent also wrote the two large trees of pair class nodes of (T19) again. In the 15 files of (T19) that \file{treecheck} read, the largest $W$ is 8{,}256, no entry with a line \texttt{W} has more than 11 blocks, and \file{treechk6} closed 15 of 15. (\file{designs/treecheck2p-W-range.md}, version 2, Sections 8.3 and 8.4: a measurement by the author of the generator on its own machine. The orchestrator read its logs with a script of its own and compared byte counts and sha256 values with the stored records of Verifier 2; see Claim~\ref{C:trees4725}.) \emph{Not measured:} the streams of the reductions agent's generator for that claim that are not stored, which are three large trees of (T19), 98 trees of (T178) and 33 streams of (T80); and the 975 streams of (T178) that the designs agent's generator wrote on Verifier 2's machine, which only checkers with the limits read. (Of the reductions agent's streams, the three large trees and 78 of the 98 were produced again on 18 and 19 November 2026, with the byte count and the sha256 of the stored lines, and were read by the published checker; their scales were not scanned.) For all of them the scale is bounded by the readings of the generators only ($W\le8{,}256$), and the number of blocks by lines that the checkers printed, where such lines are stored: at most 11 for the trees of (T19) and (T178) of the reductions agent's generator, and at most 13 for 19 of the 33 streams of (T80) of the reductions agent's generator; for the other 14 there is only the limit of 20 blocks of the checker. With these bounds $126\cdot2^kW$ is below $2^{63}$ by a factor of at least $2^{23}$ in what the reductions agent's checkers read (the audit of (L2)).")
rep(f, r"(Sources: \file{designs/treecheck2p-W-range.md}, version 1, Sections 0 to 2, 7 and 8;",
 r"(Sources: \file{designs/treecheck2p-W-range.md}, Sections 0 to 2, 7 and 8, read in version 1, and version 2 of 19 November 2026 for its Sections 8.3 and 8.4 (the pass over the streams of Claim~\ref{C:trees4725}) and for its corrected Section 8.1; by its header version 2 differs from version 1 in Section 8 and in the sentences that refer to the pass;")
rep(f, r"\file{designs/integer-ranges.md}, version 1, Sections 0, 4 and 5; \file{designs/appendixG-reading.md}, findings 10 to 15, for the limits and tolerances. Version 2 of the designs agent's report, with the results of its pass over the streams of Claim~\ref{C:trees4725}, was announced and was not in the folder of the project when this draft was closed.)",
 r"\file{designs/integer-ranges.md}, Sections 0, 4 and 5, read in version 1 (by its header version 2 differs only in the sentences on the pass); \file{designs/appendixG-reading.md}, findings 10 to 15, for the limits and tolerances.)")
rep(f, r"``D2'' stands for version 2 of the report of the designs agent on its checkers (\texttt{designs/treecheck2p-W-range.md}), which was announced.}",
 r"``D2'' stands for version 2 of the report of the designs agent on its checkers (\texttt{designs/treecheck2p-W-range.md}, 19 November 2026), a rerun and a measurement by the author of the programs on its own machine.}")
rep(f, r"8{,}256, $k\le11$ over all 15 (D, by a message in the status log of 19 November 2026; report D2 awaited)", r"8{,}256, $k\le11$ over all 15 (D2)")
rep(f, r"on the machine of D, all 15 (a message of D in the status log of 19 November 2026; report D2 awaited)", r"on the machine of D, all 15 (D2)")
rep(f, r"Not stored: $W\le8{,}256$ by the reading of the generator (D, author); measurement: open (D2)", r"All 147 streams, written again: at most 8{,}256, $k\le13$ (D2)")
rep(f, r"without them for the other four UV trees. By \file{treechk6}: open (D2)", r"without them for the other four UV trees. \file{treechk6}, on the machine of D, closed the 147 streams written again (D2)")
rep(f, r"$k\le11$ by the logs of the checker (A); not measured&class (ii)", r"$k\le11$ by the logs of the checker (A); written again and read by \file{tree_check_fast.cpp} (A), scales not scanned&class (ii)")
# table of documents
def row(path,ver):
    n,hs,h=shasplit(path); return r"\path{%s}&%s&%s&\texttt{%s}\\"%(path,ver,n,hs)
t=load(f)
def reprow(path,ver,extra=''):
    global t
    m=re.search(r"\\path\{%s\}&[^&]*&[^&]*&\\texttt\{[0-9a-f]{32}\\allowbreak [0-9a-f]{32}\}\\\\"%re.escape(path), T[f])
    assert m,path
    T[f]=T[f].replace(m.group(0), row(path,ver)+extra)
reprow('designs/treecheck2p-W-range.md','2')
reprow('designs/tests/treecheck2p-W-range.zip','')
reprow('designs/integer-ranges.md','2')
reprow('reductions/integer-ranges.md','2')
reprow('reductions/integer-ranges-tests.zip','', '\n'+row('reductions/integer-ranges-degenerate-A.md','1')+'\n'+row('reductions/integer-ranges-degenerate-B.md','1')+'\n'+row('reductions/integer-ranges-tests-2.zip',''))

# ---------------- s9-status.tex
f='s9-status.tex'
between(f, r"In the state of the status board when this stage was closed (\file{STATUS.md}, version 341 of 18 November 2026, 23:46 UTC, sha256",
 r"The whole caveat has about 5{,}900 characters;",
 r"In the state of the status board that was read when this stage was closed (\file{STATUS.md}, version \STV, read on 19 November 2026 at \STT{} UTC by the clock of the author's machine, sha256 \STSHA) the caveat is a text condensed on 18 November 2026 at 23:46 UTC, with later changes in its points (a), (b) and (e). The text that the condensed one replaces, which had grown during the evening, is kept word for word in \file{STATUS-caveat-xi-history.md}. The caveat begins: ``A defect in the tree checkers. Every tree checker used in the chain except Verifier 2's \texttt{treechk2} to \texttt{treechk6} does part of its arithmetic in 64-bit integers without a limit on the numbers it reads, and accepts a crafted certificate with a false statement''. It says ``No run of the chain is shown wrong''. It then says what the row of the bound rests on now: the acceptance of the 1{,}306 trees by \texttt{treechk6}, with Proposition W and the hypothesis on the digits; that the second checker ``computed exactly on all 1,306 streams''; and the stored records of the build. Under the word OPEN it has five points. Point (a) is marked ``CLOSED 2026-11-19, 00:17 UTC'': it is ``the second reading with \texttt{treechk6} of the 147 streams of Claim C11 that are not stored and of the 15 files of the pair class nodes of (T19)'', with the result ``147 of 147; 6,952,187 certificate entries, invalid 0'' and ``the 15 files likewise (15 of 15)''. Point (b) is now called ``a limit of the record that stays; no task is open for it'': ``for 70 of the runs of Claim C11 no checker output of the time is stored: the word VALID was typed into a table''; what exists for them are the records of Verifier 2's \texttt{treechk5} ``with the same byte count and sha256 and, since 19 November, the complete checker output of the pass of (a) for all 147 streams, which is a rerun and not the run of record''. Open stay: (c) that ``for 975 lines of (T178) no record names the checker of the first pass''; ``(d) the reading of the checkers rule by rule (structure agent) and a second agent's reading of the corollaries for \texttt{treechk2} to \texttt{treechk5}''; and (e) the audits of the integer ranges and of degenerate options of all programs behind the computational claims. Under (e) the caveat reports two findings. The first is from the second reading of the reductions agent's audit by the literature agent: ``the stated ranges are right as sufficient conditions, but the audit understated the defect: the reductions agent's C++ checkers accept a false bound already from about twice the stated limit of W''; ``no run is touched (W at most 8,256 in the streams)''. The second is from the solvers agent's audit: ``the level-5 engine treats an empty or cut list as a shorter list, and the acceptance chain accepts such logs when the meta file carries the hash of the right list''; ``for every engine run of record the numbers of list members and of roots in the logs were compared with the list by the solvers agent and are equal''. (Claim C11 of the status board is Claim~\ref{C:trees4725} of this paper.) The whole caveat has about \STCH{} characters;")
t9=load(f)
assert t9.count(r'\newcommand{\STV}')==0
T[f]="% state of STATUS.md read at close; rewritten by checks/fill_status.py\n\\newcommand{\\STV}{0}\n\\newcommand{\\STT}{00:00}\n\\newcommand{\\STSHA}{\\sha{0}}\n\\newcommand{\\STCH}{0}\n"+T[f]
open('/tmp/upd54_T.done','w').write('')
for f,t in T.items(): open(P+f,'w').write(t)
print('written',list(T))
