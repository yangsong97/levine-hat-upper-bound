P = '/home/factory-user/work/hats/paper/'
def rep(f, old, new, cnt=1):
    s = open(P+f).read()
    c = s.count(old)
    assert c == cnt, (f, c, old[:90])
    s = s.replace(old, new)
    open(P+f, 'w').write(s)
    print('ok', f, cnt, old[:60].replace('\n',' '))
B='checks/changes-stage4-base.md'
rep(B, "**The author then read all twelve places against the text of the audit himself**", "**The author then read all twelve places against the text of the audit itself**")
rep(B, "The paper states for Claim C10 what the author read himself.", "The paper states for Claim C10 what the author read in the files itself.")
rep(B, "- The proof of Proposition B on the search $\\mathcal A_4(L)$ (the proof of $\\max H_4=\\frac{57}{160}$) has been read by no second agent.", "- The proof of the proposition on the search $\\mathcal A_4(L)$ (Proposition `prop:B:A4`, the proof of $\\max H_4=\\frac{57}{160}$) has been read by no second agent; it was published ahead as stage 4a for that reading.")
rep(B, "F1: 1 narrowed, 2 closed, 3 open, 4 as above, 5 open. F2: 1 and 2 closed, 3 narrowed. G: 1, 2, 5, 6 closed (2 as a question of fact: which report verifies rules (D) and (F)), 3 and 4 open.", "F1: 1 narrowed, 2 closed, 3 unchanged, 4 as above, 5 unchanged. F2: 1 and 2 closed, 3 narrowed. G: 1, 2, 5, 6 closed (2 as a question of fact: which report verifies rules (D) and (F)), 3 and 4 unchanged.")
rep(B, "The changes are: one new paragraph \"The check of this part by a second agent\" and one \"The reading of this part by the author of its sources\" at the head of each appendix; provenance paragraphs;", "The changes are: new paragraphs at the head of each appendix on its check by Verifier 2 and, in F1 and F2, on its reading by the structure agent, the author of their sources; provenance paragraphs;")
M='checks/mk_changes.py'
rep(M, 'out.append(f"""# Changes of the paper, stage by stage (stage 1 to stage 3)', 'out.append(f"""# Changes of the paper, stage by stage (stage 1 to stage 4)')
rep(M, "open(P+'changes.md','w').write('\\n'.join(out))", "out.append(open(P+'checks/changes-stage4.md').read())\nopen(P+'changes.md','w').write('\\n'.join(out))")
R='checks/mk_reformulations.py'
rep(R, "## Other appendices\\n\\nTo be added from the notes of each appendix when the appendix is included in a stage.\\n", "## Other parts\\n\\nAppendix J states no theorem and has no marks; its notes (`aJ-notes.md` in the source archive) say where its figures come from. Sections 7 to 12 have no marks: Section 7 states the claims in the words of this paper, and their sources are named in Appendix J.\\n")
