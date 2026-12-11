#!/usr/bin/env python3
# upd_main91.py : stage 7, part 4.  Three corrections after the first test build (see upd_main88-91-changes.md).
P = '/home/factory-user/work/hats/paper/'
def rep(f, old, new, cnt=1):
    s = open(P + f).read()
    assert s.count(old) == cnt, (f, old[:90], s.count(old))
    open(P + f, 'w').write(s.replace(old, new))
rep('s9-status.tex', r"""So two parts of the audits of the project have been read by their authors only: this addendum, and the section of version 2 of Verifier 2's audit on its four programs behind Claim~\ref{C:H4}, which was written after the second reading of version 1.""",
    r"""So two parts of the audits of the project have no second reader: this addendum, and the section of version 2 of Verifier 2's audit on its four programs behind Claim~\ref{C:H4}, which was written after the second reading of version 1 (no document of the folder is a second reading of it; searched for this paper on 19 November 2026 at 05:48 UTC).""")
rep('main.tex', r"""in Sections~\ref{sec:claims} and~\ref{sec:status} and in Appendices~\ref{app:B}, \ref{app:C}, \ref{app:G} and~\ref{app:J}. They report two things.""",
    r"""in Sections~\ref{sec:claims} and~\ref{sec:status} and in Appendices~\ref{app:B}, \ref{app:C}, \ref{app:G} and~\ref{app:J}, and the two generated numbers of the manifest in Section~\ref{sec:repro}. They report two things.""")
f = 'checks/changes-stage7-base.md'
rep(f, "Provenance of the appendix: one sentence. Table of files of the appendix: one row, and its caption.", "Provenance of the appendix: two sentences. Table of files of the appendix: one row, and its caption.")
rep(f, "List of what stays not covered, first item: three sentences (the audit by the author exists; what has been read by its author only; the section of version 2 of Verifier 2's audit on its own four programs was written after the second reading of version 1).",
       "List of what stays not covered, first item: two sentences (the audit by the author exists, and what has been read by its author only; the section of version 2 of Verifier 2's audit on its own four programs was written after the second reading of version 1).")
rep(f, "three sentences after the three further ways of Verifier 2 (the four findings accepted, eight added, none touching a stored run; the checked runs);",
       "two sentences after the three further ways of Verifier 2 (the four findings accepted and eight added; none touching a stored run, with the checked runs);")
rep(f, "which parts of the audits have been read by their authors only).", "which two parts of the audits have no second reader).")
rep(f, "The box \"State of this draft\" on the title page names stage 7, says what the stage is, and keeps a short account of what stage 6 had worked in.",
       "The box \"State of this draft\" on the title page names stage 7, says what the stage is (it now also names the two generated numbers of Section 10, which the box of stage 6 had not named), and keeps a short account of what stage 6 had worked in.")
print('upd_main91 applied')
