#!/usr/bin/env python3
# upd_main123.py : stage 11, part 2: the remarks of Verifier 2's comparison of stage 10 with stage 9, as the orchestrator passed them
# on (10 December 2026).  (i) "the editor" and "the editor of the paper" were a third name of the reductions agent in Appendix G and
# in one place of Appendix J: the name is given up.  R10-1: the reason of exception (e) of Section 10 is reworded; by the order of the
# orchestrator the new words replace the old ones in the records of stage 10 as well, and this program does not carry the old words
# (it addresses the place by a line number, the sha256 of the old line and two offsets; second issue of the archive).  R10-2 and rule (b): the report beside the paper is that of the comparison of stage 11
# with stage 10.  R10-3: one item more in the list of what the check of stage 9 did not cover.  The box of the title page and the
# passage on the present stage of Section 9.1, for stage 11.
import re, hashlib
P = '/home/factory-user/work/hats/paper/'
buf = {}
def get(f):
    if f not in buf: buf[f] = open(P + f).read()
    return buf[f]
def rep(f, old, new, cnt=1):
    s = get(f); assert s.count(old) == cnt, (f, s.count(old), old[:90])
    buf[f] = s.replace(old, new)

# ---------------------------------------------------------------- (i) the editor
n = 0
for f, want in (('aG-trees.tex', 15), ('checks/aJ-tpl-3.tex', 1)):
    s = get(f); k0 = len(re.findall(r'\b[Ee]ditor\b', s)); assert k0 == want, (f, k0)
    for old, new in (("statements of the editor of the paper, the reductions agent, of 18 November 2026", "statements of the reductions agent of 18 November 2026"),
                     ("the editor of the paper", "the reductions agent"), ("The editor's", "The reductions agent's"), ("the editor's", "the reductions agent's"),
                     ("The editor", "The reductions agent"), ("the editor", "the reductions agent")):
        s = s.replace(old, new)
    assert not re.findall(r'\b[Ee]ditor\b', s), f
    buf[f] = s; n += k0
assert n == 16

# ---------------------------------------------------------------- R10-1: the reason of exception (e)
# The place is addressed without its words: file, line number (from 1), sha256 of the old line, the two offsets in that line
# between which the old reason stood, and the sha256 of the line after the replacement.
NEWPH = "because parts of them are not written for a public reader (decision of the orchestrator of 10 December 2026)"
PLACES = (
    ('s10-repro.tex', 15, 'ffce6533ef4cc7dbd4bdd2df5b371e4471d46b5ae644f8356574fc64699ed482', 1762, 1910, 'f064c1a45ed72097c7edf5fdd6b1d31069ffdc4c44254e59becdb0dcc6b78155'),
    ('checks/changes-stage10-base.md', 44, 'a22c475a6912940e2be4198bc46d17093e43d3ba6b4c2a436b8386098a1f9f33', 236, 384, 'dc22cfe43a99666b40a29850ab59056fc4f85bdcbf9df38b7752c99add4592b5'),
    ('checks/changes-stage10.md', 61, 'a22c475a6912940e2be4198bc46d17093e43d3ba6b4c2a436b8386098a1f9f33', 236, 384, 'dc22cfe43a99666b40a29850ab59056fc4f85bdcbf9df38b7752c99add4592b5'),
    ('changes-stage10-wording.md', 118, '866891620ff5482c2452695aa0fb5f512eb7e000bde2fd2179b15961e9db98d2', 177, 325, '0a5d57d5ff8bd263204adef76a05d441361d2f2691951ff5622e5ffbb7b11202'),
    ('changes.md', 924, 'a22c475a6912940e2be4198bc46d17093e43d3ba6b4c2a436b8386098a1f9f33', 236, 384, 'dc22cfe43a99666b40a29850ab59056fc4f85bdcbf9df38b7752c99add4592b5'),
)
sha = lambda t: hashlib.sha256(t.encode()).hexdigest()
for f, ln, h0, a, b, h1 in PLACES:
    L = get(f).split('\n'); assert sha(L[ln - 1]) == h0, (f, ln, 'the line is not the one of stage 10')
    L[ln - 1] = L[ln - 1][:a] + NEWPH + L[ln - 1][b:]; assert sha(L[ln - 1]) == h1, (f, ln)
    buf[f] = '\n'.join(L)

# ---------------------------------------------------------------- R10-3: the list of what the check of stage 9 did not cover
f = 's9-status.tex'
rep(f, "the two records of changes as documents; the changed files that are not source files of the text, which it classified and did not read line by line;",
    "the two records of changes as documents; the report of the writer of the paper that accompanies each stage (report (b)), which it did not read beyond its hash; the changed files that are not source files of the text, which it classified and did not read line by line;")

# ---------------------------------------------------------------- Section 9.1: the tenth stage, its comparison, and the present stage
OLD9 = r"\emph{The present stage,} the tenth, is the version for the release. Besides the answers to this check it has the line of authors and the licence, by decisions of the author of 10 December 2026; with the author named it says plainly that the author of \cite{Y} is the author of this paper (Sections~\ref{sec:status:inputs} and~\ref{sec:credit}), and it calls the agent that wrote the text the writer of the paper. Verifier 2's comparison of this stage with the ninth is made after the stage is closed and is not reported in this paper; its report is to be published beside the paper in the release, as the file \file{verification2/paper-stage10-check.md}."
NEW9 = r"\emph{The tenth stage} (10 December 2026) was written as the version for the release. Besides the answers to this check it has the line of authors and the licence, by decisions of the author of this paper of 10 December 2026; it says plainly that the author of \cite{Y} is the author of this paper (Sections~\ref{sec:status:inputs} and~\ref{sec:credit}), and it calls the agent that wrote the text the writer of the paper. Verifier 2 compared the tenth stage with the ninth after it was closed and sent its results to the orchestrator, which passed them on to the writer of the paper (messages of 10 December 2026; when the eleventh stage was closed, no report of this comparison was in the folder of the project). By these messages all 445 environments are the same in the two stages, the two findings and the remarks R9-1 and R9-3 of the check of the ninth stage are taken up, no sentence suggests a person behind the announcing repository, and no identifier was found. It has one finding, on wording: in many sentences the words \emph{the author} without an addition still meant an AI agent, the author of a program or of a report, so that under a title page that names a person they could be read as if that person had written or run a program; and in Appendix~\ref{app:G} the reductions agent had a third name, \emph{the editor}. \emph{The present stage,} the eleventh, answers this. Such a place now names the agent or the item whose author is meant; the convention is stated at the head of this section and on the title page; the person named on the title page is called the author of this paper in every place; and the name \emph{the editor} is given up. The places that keep the words, in quotations of reports, are listed with their meaning in the file \file{checks/bare-author-list.txt} of the sources of this paper. On two remarks of the same comparison the reason of exception (e) of Section~\ref{sec:repro} is reworded, and one item is added above to the list of what the check of the ninth stage did not cover. Verifier 2's comparison of the present stage with the tenth is made after the stage is closed and is not reported in this paper; its report is to be published beside the paper in the release, as the file \file{verification2/paper-stage11-check.md}."
rep(f, OLD9, NEW9)

# ---------------------------------------------------------------- main.tex : the box
s = get('main.tex')
i = s.index(r"\textbf{State of this text (stage 10 of 10 December 2026,")
j = s.index(r"A mark such as \textsuperscript{\textsf{\scriptsize[R\,A.3]}} points to the list of reformulations that accompanies the paper.")
assert 0 < i < j and s[i:j].count('\n') == 0
BOX = r"""\textbf{State of this text (stage 11 of 10 December 2026, 23:30 UTC by the clock of the machine of the writer of the paper; the version for the public release).} This stage is stage 10 (10 December 2026, 22:26 UTC) with the finding and the remarks of Verifier 2's comparison of that stage with stage 9 worked in. The finding is on wording: where \emph{the author} alone meant an AI agent, the text now names the agent, or the program or report whose author is meant. \emph{Since stage 4 no numbered statement and no proof has been changed.} For stages 5 to 9 Verifier 2 has confirmed this in reports of comparisons of its own, and for stage 10 in a message; for this stage it is computed by the writer of the paper. Verifier 2's comparison of this stage with stage 10 is made after the stage is closed and is not reported in the paper; its report is to be published beside the paper in the release (\file{verification2/paper-stage11-check.md}). Verifier 2 has checked stage 4; its verdict is ``No error and no gap in a statement or a proof of stage 4''. The proof of $\max H_4=\frac{57}{160}$ in Appendix~\ref{app:B}, which no second agent had read before stage 4, was verified by it and read separately by the structure agent, each with a run of the search by a program of its own. Stage 10 named the author of this paper and the licence on the title page and said plainly that the author of the earlier repository \cite{Y} is the author of this paper (Sections~\ref{sec:status:inputs} and~\ref{sec:credit}). Stages 5 to 9 changed sentences on evidence, on programs, runs and files, on the state of the literature and on the release. The file \file{paper/changes.md} lists every change since stage 4, stage by stage (Section 14 for this stage; \file{paper/changes-stages1-3.md} has the stages before), and the files \file{paper/changes-stage4-wording.md} to \file{paper/changes-stage11-wording.md} give the old and the new wording of each changed paragraph. Section~\ref{sec:status} and Appendix~\ref{app:J} describe the records of the project as they stood at the times named there. """
buf['main.tex'] = s[:i] + BOX + s[j:]

for f_, s_ in buf.items():
    open(P + f_, 'w').write(s_)
print('upd_main123 applied:', sorted(buf))
