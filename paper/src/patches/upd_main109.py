#!/usr/bin/env python3
# upd_main109.py : stage 9, part 2: the three findings on wording of Verifier 2's check of stage 8 that the orchestrator
# passed on (S8-1, S8-2, S8-3).
P = '/home/factory-user/work/hats/paper/'
buf = {}
def get(f):
    if f not in buf: buf[f] = open(P + f).read()
    return buf[f]
def rep(f, old, new, cnt=1):
    s = get(f); assert s.count(old) == cnt, (f, s.count(old), old[:90])
    buf[f] = s.replace(old, new)
# S8-1
rep('s11-credit.tex', r"the best bound obtained without a computer that we know of (state of 10 December 2026); we do not use their method.",
    r"the best bound obtained without a computer in a public source that we know of (state of 10 December 2026); we do not use their method.")
# S8-2
rep('s11-credit.tex', r"the lowest bound whose argument and programs are public is $\frac{17}{48}$ \cite{Y}, which is not peer reviewed; the bound of this paper dates from 12 November 2026 and is not peer reviewed; the lowest value announced",
    r"the lowest bound whose argument and programs were public on that day is $\frac{17}{48}$ \cite{Y}, which is not peer reviewed; the bound of this paper dates from 12 November 2026, is not peer reviewed, and was not public on that day (this is the state before the release of this paper); the lowest value announced")
# S8-3
rep('s10-repro.tex', r"from the folder and from stage 7 of this paper (its record: \file{release/README.md}, sha256 \sha{91e9f80d\ldots d7c0}, and \file{release/checks.md}, sha256 \sha{3a5b361e\ldots 2cb8}, read for this stage on 10 December 2026). It holds",
    r"from the folder and from stage 7 of this paper. It holds")
rep('s10-repro.tex', r"They are not in every case the values of the released files. By the record of the release agent, 791 of the 793 files of the manifest of stage 7 are released, and 374 of them are changed, because identifiers of machines, of sessions and of the folder are replaced in them by placeholders and, in five archives, because members are left out. The file \file{release-records/FILES.tsv} of the release gives, for every released file, the sha256 of Appendix~\ref{app:J} and the sha256 of the released file; Section~\ref{sec:J:manifest} has the details.",
    r"They are not in every case the values of the released files. The release has a manifest of its own, the file \file{MANIFEST.sha256}, with the sha256 of every file that it holds, and the table \file{release-records/FILES.tsv}, which gives, for every released file, the sha256 of Appendix~\ref{app:J} and the sha256 of the released file. By the record of the release agent as it stood on 10 December 2026, 791 of the 793 files of the manifest of stage 7 were released in that build, and 374 of them were changed, because identifiers of machines, of sessions and of the folder are replaced in them by placeholders and, in five archives, because members are left out. The release is to be built again with the present stage of the paper, and a later build states its own counts in its records. Section~\ref{sec:J:manifest} has the details.")
f = 'checks/aJ-tpl-5.tex'
s = get(f)
i = s.index(r"What follows is from the record of that agent (\file{release/README.md}, sha256 \Jh{"); j = s.index(r"Of the 793 files, 791 are released, under the paths of this appendix.")
assert 0 < i < j and s[i:j].count(r'\Jh{') == 2 and s[i:j].rstrip().endswith("the author of this paper has not repeated its comparisons.")
buf[f] = s[:i] + r"What follows are the counts of that build, from the record of the release agent as it stood on 10 December 2026 (in the release, the file \file{README.md} and the files of \file{release-records/}). The author of this paper has not repeated the comparisons. The release is to be built again with the present stage of the paper, and a later build states its own counts in its records. " + s[j:]
rep(f, r"Of the 793 files, 791 are released, under the paths of this appendix.", r"Of the 793 files, 791 were released, under the paths of this appendix.")
rep(f, r"Of the 791 released files, 417 are identical byte for byte and 374 are changed. They are changed because", r"Of the 791 released files, 417 were identical byte for byte and 374 were changed. They are changed because")
rep(f, r"and \file{release-records/LEFT-OUT.tsv} lists what was left out, with its sha256.", r"and \file{release-records/LEFT-OUT.tsv} lists what was left out, with its sha256. The file \file{MANIFEST.sha256} of the release has the sha256 of every file that the release holds.")
for f, s in buf.items():
    assert '91e9f80d' not in s and '3a5b361e' not in s, f
    open(P + f, 'w').write(s)
print('written', sorted(buf))
