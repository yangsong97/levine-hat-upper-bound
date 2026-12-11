#!/usr/bin/env python3
# mk_report_b.py HH:MM : writes paper/report-b.md from the published files of stage 11 and the sources
import sys, re, os, glob, hashlib
P = '/home/factory-user/work/hats/paper/'
S = __import__('os').environ['HATS_FOLDER']
T = sys.argv[1]
import datetime; _d = datetime.datetime.now(datetime.timezone.utc); D = '%d %s %d' % (_d.day, _d.strftime('%B'), _d.year)
sha = lambda f: hashlib.sha256(open(f, 'rb').read()).hexdigest()
docs = ['paper/hat-game-bound.pdf', 'paper/paper-src.zip', 'paper/changes.md', 'paper/changes-stages1-3.md', 'paper/changes-stage4-wording.md', 'paper/changes-stage5-wording.md', 'paper/changes-stage6-wording.md', 'paper/changes-stage7-wording.md', 'paper/changes-stage8-wording.md', 'paper/changes-stage9-wording.md', 'paper/changes-stage10-wording.md', 'paper/changes-stage11-wording.md', 'paper/reformulations.md', 'paper/source-errata.md', 'paper/s0-table.md', 'paper/outline.md', 'paper/stage4a-appendixB.zip', 'paper/reviews.zip']
o = []
o.append('# Report (b) on the paper: files, counts, reformulations, places without a report of their own, [GAP] marks')
o.append('')
o.append('Owner: reductions agent (since stage 10 the paper calls it the writer of the paper; the author named on its title page is the person who started and directed the project). State: %s UTC, %s, by the machine clock of the reductions agent. This report belongs to stage 11 of `paper/`, the version for the public release, which is stage 10 with the finding and the remarks of the comparison of that stage by Verifier 2 worked in; stage 10 was stage 9 with the check of that stage by Verifier 2 worked in, with the line of authors and with the licence; stage 9 was stage 8 with the check of that stage worked in, and stage 8 was stage 7 with the short check of that stage worked in and with the changes for the public release of the proofs and programs (10 December 2026). Every part of the paper is released. No sub-agent task was used for stages 8 to 11. Every number in it is computed from the files named; where a statement is by the author of a program or a document and not by a second agent, the paper says so at the place, and this report does not repeat it.' % (T, D))
o.append('')
o.append('## 1. Files')
o.append('')
o.append('| document of the shared folder | bytes | sha256 |')
o.append('|---|---|---|')
for d in docs:
    o.append('| `%s` | %s | `%s` |' % (d, f"{os.path.getsize(S + d):,}", sha(S + d)))
o.append('')
o.append('`paper/checks/` holds three archives of earlier stages (the programs and files for the defect of the checkers and the states of the reductions agent\'s checker); they are unchanged.')
o.append('')
o.append('## 2. The PDF')
o.append('')
o.append(open('/tmp/report_b_pdf.txt').read().strip())
o.append('')
o.append('## 3. Reformulations')
o.append('')
r = open(P + 'reformulations.md').read()
o.append('`paper/reformulations.md` lists every place where the paper departs from the wording of the verified internal documents. A mark `[R X.n]` in the PDF points to an entry. Counted in the file:')
o.append('')
o.append('| part | entries |')
o.append('|---|---|')
secs = re.split(r'(?m)^## ', r)[1:]
for s in secs:
    title = s.split('\n', 1)[0].strip()
    body = s.split('\n', 1)[1] if '\n' in s else ''
    marks = set(re.findall(r'R (?:A|B|C|D|E|F1|F2|G|H|I)\.\d+', body))
    rows = len([l for l in body.split('\n') if l.startswith('| ') and not l.startswith('| mark') and not l.startswith('|---') and not re.match(r'\| ?-+', l)])
    o.append('| %s | %s |' % (title, ('%d marks' % len(marks)) if marks else ('%d rows' % rows if rows else 'text')))
o.append('')
o.append('By the rule at the head of that file no entry changes a statement in substance; a reader who finds that one does has found an error of the paper.')
o.append('')
o.append('## 4. Everything that has no verifying report of its own (Section 9.6 of the paper)')
o.append('')
t = open(P + 's9-status.tex').read().split('\n')
stv = re.search(r'\\newcommand\{\\STT\}\{([^}]+)\}', '\n'.join(t)).group(1)
std = re.search(r'\\newcommand\{\\STD\}\{([^}]+)\}', '\n'.join(t)).group(1)
rows = []
for i, l in enumerate(t):
    m = re.match(r'^%ROW (\S+) ::(.*)::\s*(\d+)\s*$', l)
    if m:
        cells = t[i + 1].split('&')
        third = cells[2].strip() if len(cells) > 2 else ''
        st = re.match(r'\\emph\{([^}]+)\}', third)
        state = st.group(1).strip().rstrip(':,.') if st else 'see the row'
        rows.append((m.group(1), m.group(2).strip(), state))
from collections import Counter
c = Counter(x[2] for x in rows)
o.append('The table of Section 9.6 has %d rows (state of %s, %s UTC). A row is a statement or a group of statements of the paper that is new in the paper, or assembled from several places of the sources, or a part of a computation that no second agent has repeated. Its third column names the report of a second agent that exists for it, or says that there is none. Counted by the first words of the third column:' % (len(rows), std, stv))
o.append('')
o.append('| third column begins | rows |')
o.append('|---|---|')
for k, v in sorted(c.items(), key=lambda kv: -kv[1]): o.append('| %s | %d |' % (k, v))
o.append('')
o.append('"Verified" means that a report of Verifier 2 on a stage of this paper covers the row (the row names the report and what it did not cover). No row begins "Ordered, not there" any more: the check of stage 4 by Verifier 2 exists (`verification2/paper-stage4a-check.md` and `verification2/paper-stage4-check.md`). "Read by the author of the program only" means a reading on the author\'s side and no second agent.')
o.append('')
o.append('Rows without a report of a second agent, by their labels in the source:')
o.append('')
o.append('| row | statements (labels) | third column begins |')
o.append('|---|---|---|')
for rid, labs, state in rows:
    if not state.startswith('Verified'):
        o.append('| %s | %s | %s |' % (rid, ', '.join('`%s`' % x for x in labs.split()) if labs else '(no label)', state))
o.append('')
o.append('The rows that begin "Verified" (%d) are listed in the paper only; they name what the verifying report did not cover.' % sum(v for k, v in c.items() if k.startswith('Verified')))
o.append('')
o.append('Beyond that table: the thirteen computational claims of Section 7 each end with a list "Not covered", and Section 9 has the caveats of the bound in the words of this paper. The item that report (b) of stage 4 named as the most important is closed: the proof of the proposition on the search $\\mathcal A_4(L)$ (Appendix B, the proof of $\\max H_4=\\frac{57}{160}$), on which Theorems R, P and W2$_7$ rest, was verified as a proof by Verifier 2, which also ran the search to its end with a program of its own (`verification2/paper-stage4a-check.md`), and it was read separately by the structure agent, with a further program (`structure/paper-appendixB-H4-reading.md`). What is missing for that input now, in the words of Section 9 of the paper: these two programs have each been read by the author of the other, against the definition of the search (19 November 2026), and by no further agent; each has an audit of its integer ranges and of its degenerate inputs by its author, and neither of these two audits has a second reader; no second agent has read the literature agent\'s search program as an implementation of the search; no run on a machine of another type is recorded. When that list was written, on 19 November 2026, there was no check outside the project; since 28 November 2026 there is one, a preprint of F. Ruget (HAL hal-05886729) that reports the same value from a program of its own, and the paper makes no use of it (Section 9.4 of the paper).')
o.append('')
o.append('## 5. The [GAP] marks, with their places and their state')
o.append('')
o.append('A mark `[GAP n]` stands in the text where the writer of an appendix found that the sources do not give what the paper needs at that place. Places are lines of the source files of stage 11.')
o.append('')
o.append('| appendix | mark | line(s) | begins | state |')
o.append('|---|---|---|---|---|')
state = {
 ('A', '1'): 'settled in stage 2: the node form of Lemma S0 without its hypothesis is false (erratum no. 1); Lemma A.5 (d) states the hypotheses',
 ('B', '1'): 'records a sentence of the overview that is out of date; nothing open in the paper',
 ('B', '2'): 'stays, with a new wording: the runs of record of 11 November of the second program for max H_4 have no log file and were made by earlier states of its source, not by the published program; their commands and outputs are in the transcript of the session of their author, who has published the states and run them again (19 of 19 files byte-identical); no second agent has compiled or run a state',
 ('B', '3'): 'records two sentences that are out of date (erratum no. 22); nothing open in the paper',
 ('B', '4'): 'history: the row of the status board said more than the audit supports and was corrected on 18 November',
 ('C', '1'): 'Step (D4) occurs in runs K and J; the branch has been tested since (erratum no. 21)',
 ('C', '2'): 'stays: two properties of the program are arguments about the code, not reproduced in the paper',
 ('C', '3'): 'three group facts that the sources use without a written proof; proven in the paper',
 ('C', '4'): 'the author of the condition has stated how it is to be read; stated in the text',
 ('E', '1'): 'closed by the table of versions of Verifier 2',
 ('E', '2'): 'closed for the data files; programs of other agents inside the changed archives were not compared line by line',
 ('E', '3'): 'closed by the table of versions of Verifier 2',
 ('F1', '1'): 'narrowed, not closed',
 ('F1', '2'): 'closed',
 ('F1', '3'): 'unchanged (the sources word rule (L) differently)',
 ('F1', '4'): 'closed for rule (L) as a statement with a proof; not closed for the designs agent\'s note as a text',
 ('F1', '5'): 'unchanged (differences of wording between two sources of the definitions)',
 ('F2', '1'): 'closed',
 ('F2', '2'): 'closed',
 ('F2', '3'): 'closed up to a limit: Verifier 2 compared the member `logs_step4.txt` of the present `structure/theorem-R-nodes.zip` (member 8cfdd106...6bd1) with the same member of the earlier state that its note names: the same sha256; it holds the unpacked directory of the earlier state and not the archive 0307e2ce...cbe1 itself',
 ('G', '1'): 'closed',
 ('G', '2'): 'closed as a question of fact (which report verifies rules (D) and (F)); confirmed by Verifier 2',
 ('G', '3'): 'unchanged (status lines of a source that was not updated)',
 ('G', '4'): 'unchanged (the letter (S) has two meanings in the sources)',
 ('G', '5'): 'closed',
 ('G', '6'): 'closed',
}
about = {
 ('B', '1'): 'the overview says that no second agent has checked the code of `d4list.cpp` or of the table program of the first builder',
 ('B', '2'): 'the runs of record of the solvers agent\'s computation of max H_4 of 11 November (stage 4 said: no log, command line or record of options; that statement of their author is withdrawn)',
 ('B', '3'): 'two documents say that no second engine has run in list mode',
 ('B', '4'): 'the row of the status board said "every d=4 input reproduced independently by two agents"',
 ('C', '1'): 'Step (D4) is used in runs K and J, and two verifying reports said that the branch does not occur',
 ('C', '2'): 'two properties of the program, (PC2) and (HP), are proven in the source by an argument about the code',
 ('C', '3'): 'three group facts are used in the sources without a written proof',
 ('C', '4'): 'run J: the two copies were not made on disjoint sets of machines',
 ('E', '1'): 'the verifying reports name versions 1 to 5 of the source by md5; the source is version 10',
 ('E', '2'): 'Verifier 2 used the data files of an earlier version of `reductions/d6-code-logs.zip`',
 ('E', '3'): 'the verifying report is on version 1 of the source and of its archive; the folder has version 2',
 ('F1', '1'): 'the verified version of the source note `structure/universal-nodes-D.md` is not the version in the folder',
 ('F1', '2'): 'proof of the lemma on the class maps, mode QD: what the source says of the maps',
 ('F1', '3'): 'the sources word rule (L) differently',
 ('F1', '4'): 'the report on Theorem D lists the designs agent\'s note in a version that cannot be compared with the present one',
 ('F1', '5'): 'differences of wording between the sources of the definitions of the test and of kind D',
 ('F2', '1'): '`structure/theorem-E-logs.zip` in the folder is not the file whose sha256 the verifying report lists',
 ('F2', '2'): 'Step 4 of `structure/theorem-E.md`: the bracket on the free label (erratum no. 2)',
 ('F2', '3'): '`structure/theorem-R-nodes.zip` in the folder is not the file whose sha256 the note of Verifier 2 names',
 ('G', '1'): 'the version label in the head of `reductions/d6-light.md`',
 ('G', '2'): 'which report verifies rules (D) and (F)',
 ('G', '3'): 'status lines of `reductions/rule-P-record.md` that were not updated',
 ('G', '4'): 'the letter (S) has two meanings in the sources',
 ('G', '5'): 'monotonicity of acceptance in the threshold is stated in general only in the paper',
 ('G', '6'): 'the sources have no written definition of an accepted tree',
}
files = [('A', 'aA-descent.tex'), ('B', 'aB-inputs.tex'), ('C', 'aC-search.tex'), ('D', 'aD-topblind.tex'), ('E', 'aE-twotop.tex'), ('F1', 'aF1-pairs-QD.tex'), ('F2', 'aF2-pairs-EF.tex'), ('G', 'aG-trees.tex'), ('H', 'aH-level6.tex'), ('I', 'aI-level7.tex')]
o[-2:] = ['| appendix | mark | line(s) of the mark in the source | what it is about | state |', '|---|---|---|---|---|']
seen = set()
for X, f in files:
    L = open(P + f).read().split('\n'); found = {}
    for i, l in enumerate(L):
        for m in re.finditer(r'\\textbf\{\[GAP ?(\d+)\]\}', l):
            found.setdefault(m.group(1), []).append(i + 1)
    for n in sorted(found, key=int):
        lines = sorted(set(found[n]))
        o.append('| %s | [GAP %s] | %s | %s | %s |' % (X, n, ', '.join(str(x) for x in lines), about[(X, n)], state[(X, n)]))
        seen.add((X, n))
    if X == 'A':
        lab = [i + 1 for i, l in enumerate(L) if 'label{rem:A:gap1}' in l]
        o.append('| A | Remark A.6 (the mark [GAP 1] of the notes of the appendix) | %s | Lemma S0 of the source, in its form for nodes, does not state the hypothesis that its proof needs | %s |' % (', '.join(str(x) for x in lab), state[('A', '1')]))
    elif not found:
        o.append('| %s | none in the text | | | %s |' % (X, 'the two gaps of its review were repaired in stage 2 (notes of the appendix)' if X == 'D' else ''))
missing = [k for k in state if k not in seen and k != ('A', '1')]
assert not missing, missing
o.append('')
o.append('The head paragraphs of Appendices F1, F2 and G and three provenance paragraphs of Appendices E and I mention these marks again where they give their state; those lines are not listed.')
o.append('')
o.append('Appendix J and Sections 1 to 12 have no mark.')
o.append('')
o.append(open(P + 'checks/report-b-tail.md').read().strip())
o.append('')
open(P + 'report-b.md', 'w').write('\n'.join(o))
print('report-b.md', len('\n'.join(o).encode()), 'bytes; 9.6 rows', len(rows), dict(c))
