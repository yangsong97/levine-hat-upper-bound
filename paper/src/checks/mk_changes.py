#!/usr/bin/env python3
# mk_changes.py HH:MM : writes paper/changes.md (Sections 7 to 14).  paper/changes-stages1-3.md (Sections 1 to 6) was written in stage 10 and is kept.  The sections "Changes after the review" of the notes of
# Appendices D, E, I are included as they stand.
import sys,re,hashlib
P='/home/factory-user/work/hats/paper/'
def sec(fn,pat):
    s=open(P+fn).read()
    m=re.search(pat,s,re.M); assert m,(fn,pat)
    rest=s[m.end():]; n=re.search(r'(?m)^## ',rest)
    return (rest[:n.start()] if n else rest).strip()
def sha(fn): return hashlib.sha256(open(P+fn,'rb').read()).hexdigest()
T=sys.argv[1]
import datetime
D=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d')
out=[]
HEAD13 = f"""# Changes of the paper, stage 1 to stage 3 (Sections 1 to 6 of the record of changes)

Owner: reductions agent. State: {T} UTC, {D}, by the machine clock of the reductions agent. This document holds Sections 1 to 6 of the record of the changes of the paper, on stages 1 to 3 (18 November 2026). Until stage 9 they were the first part of `paper/changes.md`. Since stage 10 they are a document of their own, because with its Section 13 the whole record has more than 256 KiB, the most that the folder of the project takes for a text document; `paper/changes.md` has Sections 7 to 13, on stages 4 to 10, and the numbers of the sections are kept. The text of the six sections is the text of stage 9, with one exception: the sha256 values in the headings of the appendices in Sections 3 and 6 are, as at every stage, those of the source files of the present stage. In these sections "the author of the paper" means the reductions agent, the AI agent that wrote the paper; since stage 10 the paper names a person as its author and calls that agent the writer of the paper. The sections list the changes of the parts of the paper that had been published in stage 1, and the changes that the parts released in stage 2 went through after their first reading. In the text below "this file" is the record as a whole. Sections 1 to 5 describe stage 2 (22:27 UTC: `paper/hat-game-bound.pdf` 0010b49e...2076, `paper/paper-src.zip` 90519f51...70a5); Section 6 describes stage 3. "Stage 1" is `paper/hat-game-bound.pdf` of 20:49 UTC (sha256 702c7fe1...1d01c) with `paper/paper-src.zip` (00cb974d...8798); the "working draft" is `paper/working-draft.pdf` of 21:10 UTC (9ab7320b...6ff0) with `paper/working-draft-src.zip` (5e675b30...08db). Unified diffs of every file named here are in the directory `diffs/` of `paper/paper-src.zip`.

"""
HEAD = f"""# Changes of the paper, stage by stage (stage 4 to stage 11)

Owner: reductions agent. State: {T} UTC, {D}, by the machine clock of the reductions agent. Since stage 10 the title page of the paper names a person as its author, and the paper calls the agent that wrote it, the reductions agent, the writer of the paper. Sections 7 to 12 of this file are records of the stages before: there "the author of the paper", "the author" of a change or of a check and "the author's machine" mean that agent. This file lists every change of a part of the paper that had been published, from stage 4 on, one section for each stage: Sections 7 to 14. Sections 1 to 6, on stages 1 to 3, were the first part of this file until stage 9; since stage 10 they are the document `paper/changes-stages1-3.md`, because with Section 13 the whole record has more than 256 KiB, the most that the folder of the project takes for a text document. The numbers of the sections are kept, so that a reference to a section of this file in the paper, in a report or in a list stays right. Unified diffs of every source file against the stage before are in the directory `diffs/` of `paper/paper-src.zip`.
"""
out.append(f"""## 1. Parts released in stage 1 that were changed

Released in stage 1: Sections 1 to 3 and Appendix A. Section 3 and the preamble are unchanged (byte for byte). In Appendix A every statement and every proof is unchanged; the changes are in one remark and in four provenance paragraphs. Verifier 2 has checked stage 1 (`verification2/paper-stage1-check.md`, sha256 ffdc40f81888a7792db0c2655c369b94b58737c12c61e8d6ae53327c1a50e336): Appendix A verified as proofs, no error and no gap in a statement or a proof, ten findings on wording, references and outdated status. The last column names the finding where a change answers one.

| place | stage 1 | stage 2 | why |
|---|---|---|---|
| Section 1, overview, paragraph "Level 6" | "for each class node a certificate ... bounds $H_6$ on all its completions, or shows that the completions above a threshold are of one explicit type"; "$K_6\\le M_6$ always" | "certificates ... bound $H_6$ on its pair-free completions, or show that the pair-free completions above a threshold are of one explicit type", with a sentence in brackets on the class nodes with free labels; "$K_6\\le M_6$ for every pair-free partition of level 6" | Finding 5 of Verifier 2: a certificate tree bounds $H_6$ on the pair-free completions of its root. The statements of Sections 5 and 7 and of the appendices had this form already. |
| Section 1, last paragraph of the overview (the size of the computations) | "the certificates at level 6 have 11,439,961 leaves in the main family" | "the 1,306 certificate trees at level 6 that stand behind the final bound (Claim C12) have 217,660 inner nodes and 11,440,644 leaves" | Finding 6 of Verifier 2 ("the main family" is not defined), and: 11,439,961 is the number of leaves with a certificate of rule (D) only; the trees also have 681 leaves of rule (P) with a bound and 2 exempt leaves (`designs/paper-trees.md`, Section 3.3). No statement depends on the number. |
| Section 2, definition of "2-blind for a plane with a top" (top-blind) | "there are three different blocks of $P$ such that, for each pair of $t$, all labels of the two classes of the pair lie in one of the three blocks, and different pairs lie in different blocks" | the two conditions (i) "for each of the six classes, all labels of the class lie in one block" and (ii) "two classes lie in the same block if and only if they form a pair of $t$", followed by a sentence that says what this means and that nothing is required of the sub-labels | The same property, in the form of Section 4.9 of the addenda, as `structure/paper-kinds.md` proposes (Part A.2, Part C2). The words of stage 1 could be read in more than one way. |
| Section 2, definition of a node | (no such sentence) | "A direction is free in $N$ if both of its labels are unplaced, and half placed if exactly one of them is placed." | The two words are used in Lemma A.5 (d) and in Appendices B, C, E, F1, G; they were defined only where they were used. |
| Section 2, definition of nodes with free labels | "Some nodes of level 6 (the class nodes of Theorems D, E and F that have a member of kind D) come with one or two distinguished unplaced labels ..." | "Some nodes of level 6 (the nodes of the cases of Theorems D, E and F that have a member of kind D, and among them the class nodes of these theorems) ..."; two new sentences: in the class nodes the direction of a free label is half placed and every other direction is fully placed or free (computed; Appendices F1, F2); the words "free label" are used in this sense only | Appendix F1 uses the words for the node of every case, not only for the class nodes (finding of its reader). The computed fact is needed where the paper says that Lemma A.5 (d) does not apply to these nodes. |
| Appendix A, Remark A.6 | "For such a node the proof of (d) does not apply as it stands"; a mark [GAP 1]: a part of the paper that applies (d) to a node with a half placed direction "needs a separate argument; the sources of this appendix contain none" | "does not apply"; a new paragraph "Without the first property the statement of (d) is false", with a node of level 6 (ten blocks, one half placed direction) and the exact values of its eleven completions (4460 against at most 71255/16 on the pair-free ones); a new last paragraph: an application of (d) to such a node "would be wrong and not merely unproven", and the four places where the paper applies (d). The mark [GAP 1] is removed | The counterexamples of Verifier 2 (`verification2/S0-hypothesis-check.md`), which arrived after stage 1. The statement of Lemma A.5 (d) and its proof are unchanged; Verifier 2 read them in the version of stage 1 and finds the statement right and the proof complete. |
| Appendix A, provenance paragraph of Lemma A.5 | Lemma S0 verified in "Section 2" of `verification2/structure-theorem-check.md`; `d6-light.md` "version 7"; ends with the report on Lemma S0 | "Section 1 (its item A, the proofs)"; `d6-light.md` "head line Version 7, by its own change note version 8"; adds: that report is on version 2 of the addenda and the lemma is the same byte for byte in version 10; the report of Verifier 2 on the hypothesis, with what it finds; who computed the example again | Findings 3 and 8 of Verifier 2; the report on the hypothesis. |
| Appendix A, provenance paragraph of Theorem A.4 | `literature/summary.md` "version 3", sha256 5e0460ea...25e6 | "version 4", sha256 1b31cf4e...5993 | Finding 4 of Verifier 2. The sections cited have the same numbers in version 4. |
| Appendix A, provenance paragraphs of Lemma A.15 and Lemma A.17 | "the head line of version 7 says that Sections 1 to 4 are unchanged since ..."; "the head of version 2 says that no statement and no proof was changed" | Verifier 2's comparison, word by word, of the text that its report read with the present text (220 words, respectively 310 words, identical); `d6-light.md` named as "head line Version 7, by its own change note version 8" | Finding 8 of Verifier 2. |
| Title page, box "State of this draft" | stage 1 | stage 2 | |

### The ten findings of Verifier 2 on stage 1, and where each is answered

| no. | finding | answered |
|---|---|---|
| 1 | front note and Section 9.1 said that every proof and every computation was checked by a second agent | Both sentences are replaced: the front note says that the statements for which this is not so are listed in Section 9.6; Section 9.1 says what the second agent did, and that some statements have no report of their own. |
| 2 | Remark A.6 and Section 9.4: the node form without the hypothesis is false; the check is done | Remark A.6 (row above); Section 9.5, first paragraph, with a table of every place where a bound passes from pair-free completions to all. |
| 3 | provenance of Lemma A.5: Section 1 of the report, not Section 2 | row above |
| 4 | provenance of Theorem A.4: `literature/summary.md` is version 4 | row above |
| 5 | Section 1: "on all its completions", "always" | row above |
| 6 | Section 1: "11,439,961 leaves in the main family" | row above |
| 7 | Section 9.3: "eight caveats"; row 46 has eleven | Section 9.3 lists eleven; caveat (xi) is quoted in its first sentence and its list of open points from `STATUS.md`, version 338, and item 7 of Section 9.2 gives its content; Section 9.1 says which of the two checkers carries the exactness. |
| 8 | `d6-light.md` is version 8; the comparison of versions | Section 9.5, second paragraph, and the provenance paragraphs of Lemmas A.5, A.15, A.17 (rows above). |
| 9 | Section 9.1, "three separately written sets of programs, which agree on every line" | Section 9.1 and Claim C6 now say what was compared with what (kinds: two comparisons with the structure agent's; exact values: two recomputations against the record). |
| 10 | Section 9.2, the half sentence on the 25 roots | reworded: for the other 1,281 roots no second generator has produced a tree. |
| (not checked) | "Theorem 1" and "Theorem 2" of [BFG+] not found in the literature agent's documents | They are there as "[BFG+] Thm 1" and "[BFG+] Thm 2" (`literature/summary.md`, version 4, Section 1.1, rows of $3/8$ and $7/20$; `literature/credit-and-review.md`, Section 4.1), and the head of version 4 says that the numbers of Theorems 1 and 2 and of Conjecture 2 were checked against the published PDF. No change. |

## 2. Sections 4 to 6, released in stage 2: changes against the working draft

| place | working draft | stage 2 | why |
|---|---|---|---|
| Section 4, definition of (CERT$'_f$) | "a finite set $\\mathcal R$ of pair-free partitions of level 5" | "..., each with $K_5(R)>f$" | The clause of the source (addenda, Section 4.9) had been lost (finding of the reader of Appendix H). No proof uses it. Claims C6 and C7 state it for the records. |
| Section 5, first paragraph on certificate trees | the statement about the completions of a class node, for all class nodes alike; "proven by a certificate tree with root $N$" | adds the form for class nodes with free labels (only the pair-free completions in which no free label lies in its home block); "proven by certificate trees: by a tree with the root $N$ or, for a class node with free labels, by trees whose roots are the children of $N$ under rule (L)" | The sentence was too wide for the 178 + 6 + 12 class nodes with free labels (finding of the reader of Appendix H). |
| Section 5, list of the trees | "217,660 inner nodes and 11,439,961 leaves in all" | "217,660 inner nodes and 11,440,644 leaves in all (11,439,961 leaves with a certificate of rule (D), 681 leaves of rule (P) with a bound, and 2 exempt leaves)" | As in Section 1. |
| Section 6, after Theorem W2$_7$ | the proof uses Claims C2, C1 and C10 | adds "three small computations that belong to Claim C9" (the hypothesis (R2) of the plane bound at 32 reference nodes of level 7 and of level 6; the four classes of the nodes of type B) | These computations are used in the proof of Appendix I and had no claim; Claim C9 was widened for them. |

## 3. Appendices D, E, H, I, released in stage 2: changes after their first reading

Each appendix was read against its internal sources by a reader (a sub-agent of the author of the paper; a pre-check, not a verification by a second agent of the project). The reviews are published as `paper/reviews.zip`. The lists below are those of the writers who made the repairs.

### Appendix D (`aD-topblind.tex`, sha256 {sha('aD-topblind.tex')})

{sec('aD-notes.md', r'^## Changes after the review[^\n]*$')}

### Appendix E (`aE-twotop.tex`, sha256 {sha('aE-twotop.tex')})

{sec('aE-notes.md', r'^## \(f\) Changes after the review[^\n]*$')}

After that repair the author of the paper changed two places of Appendix E: the provenance paragraph of the lemma that passes to all completions now cites the counterexample of Remark A.6; and the limit marked [GAP 3] now cites version 2 of `verification2/theorem-P-C1-check.md`, Section 3.

### Appendix H (`aH-level6.tex`, sha256 {sha('aH-level6.tex')})

Review: 2 errors, 2 gaps, 10 unclear, 22 minor; by the reader no wrong proof step and no wrong number. All findings were followed except three notes without a request.

- Error 1: the definition of (CERT$'_f$) had lost the clause "each with $K_5>f$"; restored in the definition and in Section 4; the proof of Lemma F says that the smaller set meets the definition; two new paragraphs "What the corollary rests on" name the clause for runs J and K.
- Error 2: the sentence that introduces the tree statements (T19), (T178), (T80), (T14) was too wide for nodes with free labels; corrected; (T80) is stated for 74 nodes without the clause and 6 nodes with it; fact (F4) is stated for nodes without free labels, with a sentence on what is not said; new remark "How a tree statement is to be read".
- Gap 1 (proof of Lemma N, step (2)): the argument that every top has the numbering form is written out, and the count of 8 tops follows from it; one sentence on classes added in step (1); the combination of the two steps written out.
- Gap 2: the statements recalled from Appendix E are cited as statements (the corollary on the nodes, Proposition R3 (b), (c)), not as proofs; Lemma N$_B$ and Proposition TT follow the revised Appendix E (configurations of 128 nodes; Propositions R3$'$, R4$'$ for every configuration).
- Statement (K$_b$) of Corollary (MAX$_6$) is restored to the form of the source (without "or is top-blind"); one clause says that it implies the form that Proposition S8E-b needs.
- Evidence and provenance paragraphs: the reports in their own words; the report on Corollary S9 read version 1 of the note; (J1) to (J5) are not verified by that report (Claim C8); three decimals after "<" rounded up; the introduction names the claims behind the hypotheses.
- Reformulation marks H.5 to H.12 added (list in `paper/reformulations.md`). The new remark shifts the numbers of the statements of Appendix H by one from H.4 on.
- Checked after the repair by the reader's three programs (numbers, nodes, text: all OK) and by `checks/paper_numbers.py`.

### Appendix I (`aI-level7.tex`, sha256 {sha('aI-level7.tex')})

{sec('aI-notes.md', r'^## Changes after the review[^\n]*$')}

After that repair the author of the paper changed one sentence of Appendix I (the evidence for the two properties of the nodes now cites `verification2/S0-hypothesis-check.md`).

## 4. Parts that are in the PDF and not yet released

Sections 7 to 12 and Appendices B, C, F1, F2, G, J are included in their present state and will change; their changes will be listed when they are released. Since the working draft: Appendices B, C, F1, F2, G were revised after their first reading (reviews in `paper/reviews.zip`); Appendix J is new; Section 7 has a table of all computations with their claims, a wider Claim C9, and new wording in Claims C5 to C8 and C10 to C13; Section 9 has the items on the tree checkers and on the hypothesis of the pair-free reduction with its table; Section 10 is rewritten. The wording on the defect of the tree checkers is not final.

## 5. Files of stage 2

See the message of the reductions agent to the orchestrator and `STATUS.md`; the sha256 of every file is given there. Companion files: `paper/reformulations.md`, `paper/source-errata.md`, `paper/s0-table.md`, `paper/reviews.zip`, `paper/checks/*.zip`.
""")

G1=sec('aG-notes.md', r'^### What was changed[^\n]*$') if False else None
def subsec(fn,pat,endpat):
    s=open(P+fn).read()
    m=re.search(pat,s,re.M); assert m,(fn,pat)
    rest=s[m.end():]; n=re.search(endpat,rest,re.M)
    return (rest[:n.start()] if n else rest).strip()
out.append(f"""
## 6. Stage 3: Appendices F1, F2 and G released

**No part that was released in stage 1 or stage 2 has changed since stage 2**: the files of Sections 1 to 6, of Appendices A, D, E, H, I and the preamble are byte-identical with those of stage 2 (compared with the source archive of stage 2). Of the parts that are not released, Section 9 and nothing else has changed since stage 2 (below).

Each of the three appendices was read against its internal sources by a reader (a sub-agent of the author of the paper; reviews in `paper/reviews.zip`) and repaired by its writer. In Appendix G the statements and proofs are released; its last section (assumption on the checker programs, items (L1) to (L6), the table of the programs) describes a state of knowledge that was still changing when the stage was closed.

### Appendix F1 (`aF1-pairs-QD.tex`, sha256 {sha('aF1-pairs-QD.tex')})

{sec('aF1-notes.md', r'^## Changes after the review[^\n]*$')}

### Appendix F2 (`aF2-pairs-EF.tex`, sha256 {sha('aF2-pairs-EF.tex')})

Review: 1 error, 4 gaps. The writer's own record of the revision is the list of reformulations of the appendix, entries F2.11 to F2.21 (`paper/reformulations.md`), and the items marked "revision" in list (e) of `aF2-notes.md`. In short:

- Error 1 (the remark on the exchanged form of kind E, third paragraph): the sentence on "6 and 5 of the 11 recorded partitions" was wrong as worded; it is reworded and names the file it is computed from.
- Gap 1 (kind E on a hyperplane of level 6): new Lemma `lem:F2:Epat` (the definition through a transport and the definition through pattern sets agree; the patterns do not depend on the identification); the remark `rem:F2:Eimg` of the first version is removed, its content is in the lemma and in the proof of Lemma `lem:F2:img`, which now goes through transports to level 5.
- Gap 2 (Step 5 of the proofs of Theorems E and F): new Lemma `lem:F2:second`; the removed label of the pattern is an unplaced label of the node of every listed case, by the last sentence of the two computations of the lists.
- Gap 3 (Corollary `cor:F2:Fcor`): the hypothesis is stated for the 96 nodes, and the proof goes through the last paragraph of Theorem F (the first version said "as for" the corollary of Theorem E, which did not cover the case with the two kinds F in the other order).
- Gap 4 (Theorem F, Step 7): the exchange map of a case is defined by three properties of the node of the case, and the two facts that make its image the node of a case are written out.
- Words: the label of a pattern of kind D that is taken out of its pattern set is called its "removed label"; "free label" is used for nodes only (Definition 2.11).
- Counted for the revision (program `chk4.py` of the writer): in each of the 18 class nodes with a free label (6 ED, 6 F_1D, 6 F_2D) the direction of the free label is the only half placed direction; no other class node of Theorems E and F has one; no class node has both labels of a direction in one block.

### Appendix G (`aG-trees.tex`, sha256 {sha('aG-trees.tex')})

Review: 1 error, 4 gaps, 7 unclear, 11 minor; no mathematical error. The writer's table of what was changed (line numbers of the version of the writer, before the later changes of the author of the paper):

{subsec('aG-notes.md', r'^### What was changed[^\n]*$', r'^### ')}

After that repair the author of the paper changed the last section of Appendix G several times, as the facts on the defect of the checkers came in (18 November 2026, 21:25 to 22:35 UTC): the assumption on the checker programs now says that in the generality "for every stream" it is false for every checker of the project other than `treechk2` to `treechk6`; item (L1) names the Python checker `pb_check.py` as well; (L2) to (L6) are rewritten from `verification2/checker-W-range.md` (Proposition W; the tie of the two checkers of the 1,306 trees; the three tolerated forms) and from `structure/tree-checkers-reading.md` (second reading of Proposition W; Lemmas 1 to 3 on the exact ranges; the scan of 1,186 streams); the statements of the designs agent on its earlier checkers are in (L5), marked as not yet in a report; a table of all programs that read certificate numbers is new (Table "The programs that read certificate numbers"), with open cells marked; Remark `rem:G:pf` (2) cites the counterexample of Remark A.6.

### Section 9 (not released), changes since stage 2

The table of Section 9.6 has a third column (the report of a second agent that exists by now or is ordered, for each place), a new row (Definition `def:F2:pattern`, Lemma `lem:F2:img`) and one more remark in the row of Appendix H; item 7 of Section 9.2 refers to the new table of Appendix G.
""")
out.append(open(P+'checks/changes-stage4.md').read())
out.append(open(P+'checks/changes-stage5.md').read())
out.append(open(P+'checks/changes-stage6.md').read())
out.append(open(P+'checks/changes-stage7.md').read())
out.append(open(P+'checks/changes-stage8.md').read())
out.append(open(P+'checks/changes-stage9.md').read())
out.append(open(P+'checks/changes-stage10.md').read())
out.append(open(P+'checks/changes-stage11.md').read())
old13 = HEAD13 + '\n'.join(out[:2]); new = HEAD + '\n'.join(out[2:])
assert old13.count('\n## 6. Stage 3') == 1 and '\n## 7. ' not in old13 and new.count('\n## 7. Stage 4') == 1 and '\n## 6. ' not in new and new.count('\n## 13. Stage 10') == 1 and new.count('\n## 14. Stage 11') == 1
b_ = len(new.encode()); assert b_ < 250000, b_
open(P+'changes.md','w').write(new); print('changes.md', b_, 'bytes')
# changes-stages1-3.md is the file of stage 10 and is not written again: its headings name the source files of that stage
assert hashlib.sha256(open(P+'changes-stages1-3.md','rb').read()).hexdigest() == 'a0b39768183985dc6325718da212bf8eb11c6b29101ab35d91527432b89b6a84'
print('changes-stages1-3.md: the file of stage 10, not written again')
