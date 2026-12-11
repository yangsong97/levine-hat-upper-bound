P='/home/factory-user/work/hats/paper/'
T={}
def load(f):
    if f not in T: T[f]=open(P+f).read()
    return T[f]
def rep(f,old,new,count=1):
    t=load(f); assert t.count(old)==count,(f,t.count(old),old[:80])
    T[f]=t.replace(old,new)
f='checks/aJ-tpl-3.tex'
rep(f, r"(\path{designs/integer-ranges.md}, Sections 2.1, 2.2, 4 and 5; an audit by the author of the program, read by no second agent).",
 r"(\path{designs/integer-ranges.md}, Sections 2.1, 2.2, 4 and 5; an audit by the author of the program. Its part on this program was read by a second agent on 19 November; see the end of this paragraph).")
rep(f, r"Two tests of the program use the threshold 4725 whatever the command line gives; the runs used 4725.",
 r"Two tests of the program use the threshold 4725 whatever the command line gives; the runs used 4725. \emph{The second reading} (\path{solvers/designs-integer-ranges-reading.md}, 19 November: the solvers agent read version 2 of the audit and, completely, the two source files \texttt{fpbound.hpp} and \texttt{typeB.cpp}; ``A reading of the author's audit against its sources, not a new audit''). It confirms the limit: the table is bounded by $2^{15}R(R+1)/2$ with the 16 blocks that the routine admits, and it can pass $2^{31}$ ``from R = 362 rounds on and not before''; with the 32 rounds of the runs of record the bound is 17{,}301{,}504, ``a factor 124 below'' $2^{31}$. On a repetition of both runs with a private copy that records maxima, the largest entry of the table was 240{,}761 in the run of the 384 nodes and 26{,}400 in the run of the 128 nodes, and the diagonal entries, recomputed in 64 bits at every fill, ``never differed from the 32-bit table''. Both runs were repeated from the published source with the commands of the record: \texttt{twisted\_r32.out} ``is reproduced byte for byte'', and of \texttt{typeB\_r32.out} the 384 lines \texttt{NODE}, the 4 orbit lines and the line of the classes ``are reproduced exactly''. Its count of the stored outputs with a script of its own: 384 and 128 lines \texttt{NODE}, ``numbered without gap, every one with a closing verdict'', with the numbers 96, 192, 96 and 112, 16 given above. It adds five remarks that are not in the audit, none of them on a run of record. Two of them: a threshold with the denominator 0 makes the program report every node closed; and with a threshold below 4725 rule (R) still reports a closure that it does not prove at that threshold. The commands of record give no threshold, and the stored output of the twisted nodes prints ``threshold 4725/1''. \emph{Not checked in that reading:} ``The mathematics of the bound''; the construction of the 384 and 128 nodes and the orbit computation, which were ``read, not compared with the definitions of the paper''; and whether an input exists that makes the table wrap at 362 rounds.")
rep(f, "F designs/tests/appendixG-reading.zip | designs agent: the checks of its reading of Appendix G against its programs\n",
 "F designs/tests/appendixG-reading.zip | designs agent: the checks of its reading of Appendix G against its programs\nF solvers/second-readings-files.zip | solvers agent: scripts and outputs of its second readings of the audits of the designs agent (\\texttt{typeB}, \\texttt{fpbound.hpp}) and of the literature agent\n")
f='s7-claims.tex'
rep(f, r"(these are verdicts of that program; it wrote no certificate). Propositions~\ref{prop:R3p} and~\ref{prop:R4p}: certificates from one generator",
 r"(these are verdicts of that program; it wrote no certificate; its stored outputs have a line with a closure for each of the 384 and of the 128 nodes, and the solvers agent, as a second reader of the author's audit of this program, repeated both runs on 19 November 2026 with the same lines and confirmed that the one table of 32-bit integers of the program cannot wrap with the 32 rounds of the runs; it did not check the mathematics of the bound that the program uses). Propositions~\ref{prop:R3p} and~\ref{prop:R4p}: certificates from one generator")
f='checks/paper_sources.txt'
z='0'*64
rep(f, z+" 0 literature/reductions-integer-ranges-reading.md\n", z+" 0 literature/reductions-integer-ranges-reading.md\n"+z+" 0 solvers/designs-integer-ranges-reading.md\n"+z+" 0 solvers/literature-integer-ranges-reading.md\n"+z+" 0 verification2/t178-twenty-streams.md\n")
for f,t in T.items(): open(P+f,'w').write(t)
print('ok')
