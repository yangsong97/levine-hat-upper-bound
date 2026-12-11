P='/home/factory-user/work/hats/paper/'
T={}
def load(f):
    if f not in T: T[f]=open(P+f).read()
    return T[f]
def rep(f,old,new,count=1):
    t=load(f); assert t.count(old)==count,(f,t.count(old),old[:80])
    T[f]=t.replace(old,new)
rep('s7-claims.tex', r"The other 20 (5{,}238{,}976{,}232 bytes) were not read again by a checker of the reductions agent; each of them is one of the 35 streams of group (2).",
 r"The other 20 (5{,}238{,}976{,}232 bytes) were not read again by a checker of the reductions agent. Each of them is one of the 35 streams of group (2): Verifier 2 confirmed this from its stored record on 19 November 2026 (20 of 20 with the byte count and the sha256 of the present manifest, each closed by its checker with rule (R)), and the orchestrator repeated the comparison with a script of its own. Appendix~\ref{app:J} gives the four limits of that record.")
rep('checks/aJ-tpl-4.tex', r"were not read again by a checker of the reductions agent; they are among the 35 streams of the next paragraph.",
 r"were not read again by a checker of the reductions agent; they are among the 35 streams of the next paragraph. \emph{Verifier 2 on these 20} (\path{verification2/t178-twenty-streams.md}, version 1 of 19 November, 00:37 UTC; computed from its stored files, nothing produced again): ``confirmed, 20 of 20''. Its record \texttt{dtrees/redpipe\_r2.txt} has 35 lines, of which 20 are children without a stored tree; for each of the 20 the byte count, the sha256, the inner nodes and the leaves equal the line of the present \texttt{manifest.txt}, every line says \texttt{CLOSED}, and the sums are 24{,}282 inner nodes, 836{,}269 leaves of rule (D), 77 of rule (R) and 5{,}238{,}976{,}232 bytes. The orchestrator repeated the comparison with a script of its own (its message to the author of this paper; 20 of 20). The limits that the note states: the checker was \texttt{treechk5}, not \texttt{treechk6}, called with Verifier 2's own child as the root; on 12 November the driver compared each stream with the manifest of version 2 of the package, and the comparison with the present manifest was made on 19 November from the stored record; the generator was built by Verifier 2 from a file \texttt{pbb.cpp} with the sha256 of the present member; the sha256 is that of a copy that \texttt{tee} makes in the pipe, and the byte count is the one that the checker itself read; the driver deleted the output of \texttt{treechk5} for a closed child, so that only the result line is kept, and the scales of these 20 streams were not scanned.")
rep('checks/aJ-tpl-4.tex', "F literature/T178-states-reading-tests2.zip | its checks of the driver and of the two packages\n",
 "F literature/T178-states-reading-tests2.zip | its checks of the driver and of the two packages\nF verification2/t178-twenty-streams.md | Verifier 2, 19 November: the 20 trees that are not stored and were not read again, in its stored record\nF verification2/t178-twenty-streams.zip | its programs and logs\n")
for f,t in T.items(): open(P+f,'w').write(t)
print('ok')
