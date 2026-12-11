# patch-P3-s7.py : s7-claims.tex only, the compact paragraphs (c) of Claims C1 to C4, for the passages about the
# literature agent's programs and the outside repository's program. Kept apart from patch-P3.py, so that the author
# can merge by hand where another helper changed the same sentence. Source: literature/integer-ranges.md
# (sha256 7357852e...29b1), 18 November 2026. The same sentences are in patch-P3-changes.md, old and new in full.
# Usage: python3 patch-P3-s7.py <copy of /tmp/paper-base>
import sys; P=sys.argv[1].rstrip('/')+'/'
def rep(f,old,new,count=1):
    t=open(P+f).read(); n=t.count(old); assert n==count,(f,old[:70],n); open(P+f,'w').write(t.replace(old,new))

# [S01] Claim C1 (c), "The computation": the fields of the stored log | report 4.1, 5.1
rep('s7-claims.tex', r"""whose best leaf has exactly $\frac{57}{160}$, on 832 leaves;""", r"""whose best leaf has exactly $\frac{57}{160}$, on 832 leaves (the stored log of this run shows 4 threads, these numbers of nodes and leaves, and the 93 roots with 181{,}104 partitions of level 3 that a new computation of the root file from the definition by the author of the programs expects; no acceptance script reads the log);""")

# [S02] Claim C1 (c), "Not covered": thread count 0, the root file | report 3.2 (F5, F6), 5.1
rep('s7-claims.tex', r"""both programs ran on machines of one type; a check outside the project.""", r"""both programs ran on machines of one type; by tests of its author, the literature agent's search program prints its result line without a search when it is started with 0 threads, and it uses the values and the orbit sizes of its root file without a check (against this stand the 4 threads and the node count in the stored log and the new computation of the root file, which is by the author and not by a second agent); a check outside the project.""")

# [S03] Claim C2 (c), support (2): what the comparison reads, the fields of the 58 logs | report 4.2
rep('s7-claims.tex', r"""Every counter equals the published logs;""", r"""Every counter equals the published logs, by a script of the literature agent that reads the nodes, the leaves, the roots, the task total and the list size of every range; all 58 stored logs of the rerun show 291 roots, 43{,}500 tasks and 23{,}848{,}160 members of the level lists, the numbers that the literature agent's own level-4 list gives, and 0 violations;""")

# [S04] Claim C2 (c), support (3): the fields of the two logs of the literature agent's engine | report 4.2
rep('s7-claims.tex', r"""The literature agent's engine found nothing in two versions (7{,}017{,}088 and 6{,}773{,}560 nodes);""", r"""The literature agent's engine found nothing in two versions (7{,}017{,}088 and 6{,}773{,}560 nodes; each of the two stored logs shows the 291 roots and the 23{,}848{,}160 members that the level-4 list gives, a line with a node count for every root, and no report; no acceptance script reads them);""")

# [S05] Claim C2 (c), "Not covered": empty inputs, thread count | report 3.2 (F1, F2, F13), 4.2
rep('s7-claims.tex', r"""there was no rerun without one of the symmetry rules (the lex-leader rule);""", r"""there was no rerun without one of the symmetry rules (the lex-leader rule); by tests of the literature agent, the repository's program and the literature agent's engine end with a clean log on an empty or shortened root file, and the engine also when it is started with 0 threads (the numbers of roots, tasks, members and nodes in the stored logs exclude this for the runs used here; the logs of both programs do not print the number of threads);""")

# [S06] Claim C3 (c), "Two builders": the fields of the stored logs, what the checker reads | report 4.3, 5.1
rep('s7-claims.tex', r"""(40 shards on 20 machines, 905{,}555{,}957{,}924 nodes).""", r"""(40 shards on 20 machines, 905{,}555{,}957{,}924 nodes). Every stored log of these runs shows 4 threads, 0 violations of the self-check, and the number of roots (720 and 3{,}608) that a new computation of the root file from the definition by the author of the builder expects; the checker of the shards reads the thread count and the consistency of the shards and has no expected number of roots, tasks or nodes, and the single run has no acceptance script.""")

# [S07] Claim C3 (c), "Not covered": the orbit program and the comparison script on empty inputs | report 2.5, 3.2 (F10, F11), 4.3
rep('s7-claims.tex', r"""Verifier 2 says of its tests that an orbit that is missing altogether would not be seen by them;""", r"""Verifier 2 says of its tests that an orbit that is missing altogether would not be seen by them; by tests of its author, the orbit program of the literature agent's builder reads the values without computing them again and accepts an empty input, and the script of the byte comparison calls empty files identical (against this stand the numbers of lines 30{,}179, 30{,}089 and 4{,}185 in the log of the comparison, the values that Verifier 2 derived again, and the agreement with the other builder, values included);""")

# [S08] Claim C4 (c): the fields of the stored logs of the second engine | report 4.4
rep('s7-claims.tex', r"""reproduces the 1{,}161 orbits above the floor 4738.83, which contain the 962.""", r"""reproduces the 1{,}161 orbits above the floor 4738.83, which contain the 962; the 156 stored logs of that run show 5{,}362 roots, the number that the level-4 list gives, a line with a node count for every root and every part of its tasks, and 287{,}724 reports, the number of lines of the files of reports.""")

# [S09] Claim C4 (c), "Not covered" | report 4.4, 3.2 (F1, F2)
rep('s7-claims.tex', r"""\emph{Not covered:} a check outside the project. \emph{Used by:} Corollaries~\ref{cor:MAX6} and~\ref{cor:GAP6}.""", r"""\emph{Not covered:} the acceptance script of the second engine does not read the node counts and has no expected number of roots or of members (its author read these fields on 18 November 2026); by tests of its author that engine writes the log of a complete run when it is started with 0 threads or with a shortened root file, which the fields just named exclude for this run; its logs do not print the number of threads; a check outside the project. \emph{Used by:} Corollaries~\ref{cor:MAX6} and~\ref{cor:GAP6}.""")
