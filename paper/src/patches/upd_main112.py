#!/usr/bin/env python3
# upd_main112.py : stage 9, part 5: the survey of the literature agent is cited in its version 9 of 10 December 2026, the
# version for the release (order of the orchestrator), in the three places that cited version 7 for the state of 10 December.
import hashlib, os
P = '/home/factory-user/work/hats/paper/'
S = os.environ['HATS_FOLDER']
b = open(S + 'literature/summary.md', 'rb').read()
assert hashlib.sha256(b).hexdigest() == '5021ef9a2eab169896dab2044ec1b9768e90f997b9862449a2665ada6747a123' and len(b) == 72307 and b'Version 9, 2026-12-10, 21:28 UTC' in b
buf = {}
def get(f):
    if f not in buf: buf[f] = open(P + f).read()
    return buf[f]
def rep(f, old, new, cnt=1):
    s = get(f); assert s.count(old) == cnt, (f, s.count(old), old[:90])
    buf[f] = s.replace(old, new)
rep('s11-credit.tex', r"(\file{literature/summary.md}, version 7 of 10 December 2026, sha256 \sha{f03e2089\ldots b053}, Sections 1.2.0 to 1.2.2). That survey is a working document of the project. The dates and the scope of the searches rest on it alone; what it says of the sources themselves can be checked against the sources. Section~\ref{sec:repro} says which version of it the release holds.",
    r"(\file{literature/summary.md}, version 9 of 10 December 2026, sha256 \sha{5021ef9a\ldots a123}, Sections 1.2.0 to 1.2.2). That survey is a working document of the project, and version 9 is the version that was written for the release (Section~\ref{sec:repro}). Stage 8 of this paper cited version 7 (sha256 \sha{f03e2089\ldots b053}). By its head, version 9 differs from version 7 in this: one repository is named by its account, its commit and its date only, remarks on affiliations of named persons are left out, and one row of a table and one item of Section 1.2.0 are brought up to date; ``No bound and no other statement is changed.'' The author of this paper has held the sentences of this paragraph against version 9. The dates and the scope of the searches rest on the survey alone; what it says of the sources themselves can be checked against the sources.")
rep('s9-status.tex', r"(\file{literature/summary.md}, version 7 of 10 December 2026, Section 1.2.0, item 4; a working document of the project, Section~\ref{sec:repro})",
    r"(\file{literature/summary.md}, version 9 of 10 December 2026, Section 1.2.0, item 4; a working document of the project, Sections~\ref{sec:repro} and~\ref{sec:credit})")
rep('s10-repro.tex', r" (e) Of the survey \file{literature/summary.md} the release is to hold a later version than version 7, which Sections~\ref{sec:status:inputs} and~\ref{sec:credit} cite: a version without a passage of version 7 of which this paper makes no use (order of the orchestrator, 10 December 2026). (f) A document that the scan",
    r" (e) A document that the scan")
rep('s10-repro.tex', r"Where the table of Section~\ref{sec:J:docs} keeps an older version of a document than the folder holds (its head names the three documents), the release can hold only the version of the folder.",
    r"Where the table of Section~\ref{sec:J:docs} keeps an older version of a document than the folder holds (its head names the three documents), the release can hold only the version of the folder. For the survey \file{literature/summary.md} that is version 9, which was written for the release on 10 December 2026 at the order of the orchestrator and which Sections~\ref{sec:status:inputs} and~\ref{sec:credit} cite.")
for f, s in buf.items(): open(P + f, 'w').write(s)
print('written', sorted(buf))
